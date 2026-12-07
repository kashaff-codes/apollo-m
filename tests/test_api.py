"""
The serving API, with the database in the state production is actually in.

The Render PostgreSQL the deployed API used was deleted when its free period
ended, and every data endpoint — /metrics included — answered 500. These tests
point the API at a database that does not exist and check that it serves the
committed outputs instead, says so, and reports the outage in /metrics.
"""
from __future__ import annotations

import importlib
import re

import pytest

pytest.importorskip("fastapi")
from fastapi.testclient import TestClient  # noqa: E402


def _client(monkeypatch, dataset: str = "real"):
    monkeypatch.setenv("DATABASE_URL", "postgresql://nobody:nothing@127.0.0.1:1/missing")
    monkeypatch.setenv("APOLLO_DATASET", dataset)
    import api.main as api
    api = importlib.reload(api)
    return TestClient(api.app), api


@pytest.fixture
def client(monkeypatch):
    return _client(monkeypatch)[0]


def test_health_reports_the_fallback_instead_of_failing(client):
    r = client.get("/health")
    assert r.status_code == 200
    body = r.json()
    assert body["data_source"] == "csv:real_api_2026_07"
    assert body["database"].startswith("unavailable")


@pytest.mark.parametrize("path", ["/communities", "/alerts", "/alerts/high", "/summary", "/clusters",
                                  "/recommendations", "/datasets", "/communities/AskReddit",
                                  "/forecast/AskReddit", "/forecast/r/AskReddit",
                                  "/communities/r/AskReddit", "/recommendations/r/AskReddit", "/"])
def test_every_data_endpoint_answers_without_a_database(client, path):
    r = client.get(path)
    assert r.status_code == 200, (path, r.text[:200])


def test_fallback_serves_the_same_corpus_the_database_held(client):
    import pandas as pd
    from apollo_datasets import get
    want = set(pd.read_csv(get("real_api_2026_07").file("meso_report.csv"))["subreddit"])
    got = {c["subreddit"] for c in client.get("/communities").json()["communities"]}
    assert got == want


def test_forecast_is_the_future_not_the_hindcast(client):
    body = client.get("/forecast/r/AskReddit").json()
    assert body["kind"] == "future" and body["days"] == 5
    assert all(row["date"] > "2026-08-11" for row in body["forecast"])


def test_forecast_names_are_matched_whole_not_character_stripped(monkeypatch):
    """`.lstrip("r/")` turned r/relationship_advice into "elationship_advice"."""
    client, _ = _client(monkeypatch, "real_torrent_2026_08")
    r = client.get("/forecast/relationship_advice")
    assert r.status_code == 200, r.text[:200]
    assert {row["subreddit"] for row in r.json()["forecast"]} == {"r/relationship_advice"}
    assert client.get("/forecast/elationship_advice").status_code == 404


def test_unknown_community_is_404_not_someone_elses_rows(client):
    assert client.get("/forecast/definitely_not_a_community").status_code == 404
    assert client.get("/communities/definitely_not_a_community").status_code == 404


def test_metrics_report_the_outage_and_the_traffic(client):
    client.get("/communities")
    client.get("/communities")
    client.get("/communities/AskReddit")
    text = client.get("/metrics").text
    assert re.search(r"^apollo_database_up 0$", text, re.M)
    assert re.search(r'^apollo_info\{dataset="real_api_2026_07",source="csv"', text, re.M)
    assert re.search(r"^apollo_communities_total 24$", text, re.M)
    assert re.search(r'^apollo_api_requests_total\{method="GET",route="/communities",status="200"\} 2$', text, re.M)
    # bounded labels: the route template, not every name requested
    assert 'route="/communities/{subreddit:path}"' in text and "AskReddit" not in text.split("apollo_api")[-1]
    assert re.search(r'apollo_api_request_seconds_bucket\{route="/communities",le="\+Inf"\} 2', text)


def test_metrics_is_valid_exposition_format(client):
    """Every non-comment line is `name{labels} number` — what Prometheus parses."""
    line = re.compile(r'^[a-zA-Z_:][a-zA-Z0-9_:]*(\{[^}]*\})? -?[0-9.e+-]+$')
    for row in client.get("/metrics").text.strip().splitlines():
        if not row.startswith("#"):
            assert line.match(row), row


def test_recommendations_no_longer_read_a_file_nothing_writes(client):
    body = client.get("/recommendations").json()
    assert body["count"] == 24
    assert {r["recommended_action"] for r in body["recommendations"]} <= {
        "EMERGENCY_INTERVENTION", "INCREASE_MODERATION", "WARN", "NO_ACTION"}


# ── A replacement database loads itself; a dead one is reported without detail ──
def test_health_does_not_echo_the_dead_hostname(monkeypatch):
    """The deleted free-tier host used to be printed, driver text and all, to anyone who asked."""
    monkeypatch.setenv("DATABASE_URL", "postgresql://u:p@dpg-deleted-instance-a.invalid:5432/db")
    monkeypatch.setenv("APOLLO_DATASET", "real")
    import api.main as api
    api = importlib.reload(api)
    body = TestClient(api.app).get("/health").json()
    assert body["database"].startswith("unavailable")
    assert "dpg-" not in str(body) and "translate host" not in str(body)
    assert body["data_source"] == "csv:real_api_2026_07"
    assert "identical" in body["note"]


def test_summary_counts_comments_the_same_way_on_both_paths(client):
    assert client.get("/summary").json()["summary"]["total_comments_analyzed"] == 116853


class _FakeSetup:
    def __init__(self, loaded):
        self.loaded, self.calls = loaded, []

    def tables_loaded(self):
        return self.loaded

    def apply_schema(self):
        self.calls.append("schema")

    def load_data(self, out):
        self.calls.append(("load", str(out)))


def _with_fake_setup(monkeypatch, api, fake):
    import database
    monkeypatch.setattr(database, "db_setup", fake, raising=False)
    monkeypatch.setitem(__import__("sys").modules, "database.db_setup", fake)


def test_an_empty_database_is_loaded_from_the_committed_outputs(monkeypatch):
    client, api = _client(monkeypatch)
    fake = _FakeSetup(loaded=False)
    _with_fake_setup(monkeypatch, api, fake)
    api._bootstrap_database()
    assert fake.calls[0] == "schema" and fake.calls[1][0] == "load"
    assert fake.calls[1][1].replace("\\", "/").endswith("outputs/real")
    assert api._bootstrap_state.startswith("loaded real_api_2026_07")


def test_a_loaded_database_is_never_overwritten(monkeypatch):
    client, api = _client(monkeypatch)
    fake = _FakeSetup(loaded=True)
    _with_fake_setup(monkeypatch, api, fake)
    api._bootstrap_database()
    assert fake.calls == [] and api._bootstrap_state == "already loaded"


def test_bootstrap_is_skipped_without_a_database_and_can_be_switched_off(monkeypatch):
    client, api = _client(monkeypatch)
    monkeypatch.setenv("AUTO_LOAD_DATABASE", "false")
    api._bootstrap_database()
    assert api._bootstrap_state.startswith("skipped")
    monkeypatch.delenv("DATABASE_URL")
    monkeypatch.delenv("AUTO_LOAD_DATABASE")
    api._bootstrap_database()
    assert api._bootstrap_state == "skipped: no DATABASE_URL"


def test_a_failing_bootstrap_never_takes_the_api_down(monkeypatch):
    client, api = _client(monkeypatch)   # points at a database that does not exist
    api._bootstrap_database()
    assert api._bootstrap_state.startswith("failed")
    assert client.get("/communities").status_code == 200


# ── A band needs history behind it ─────────────────────────────────────────────
def test_communities_with_one_or_two_days_carry_no_alert(monkeypatch):
    """In the Oct-Nov rebuild five communities were observed for one or two days.
    Their churn cannot be computed and defaults to 0, which lifts four of them into
    LOW, the healthiest band. A band built on a default is not a finding: those rows
    keep their numbers, are flagged, and are left out of alerts and band counts."""
    c = _client(monkeypatch, "real_arctic_2026_10")[0]
    rows = c.get("/communities").json()["communities"]
    thin = {r["subreddit"] for r in rows if r["insufficient_history"]}
    assert len(rows) == 38 and len(thin) == 5
    assert all(r["observed_days"] <= 2 for r in rows if r["insufficient_history"])

    alerts = c.get("/alerts").json()
    alerts = alerts["alerts"] if isinstance(alerts, dict) else alerts
    assert not thin & {a["subreddit"] for a in alerts}
    assert len(alerts) == 33

    summary = c.get("/summary").json()["summary"]
    dist = summary["alert_distribution"]
    assert sum(dist.values()) == 33 and "LOW" not in dist
    assert summary["insufficient_history"] == 5 and summary["total_communities"] == 38


def test_a_corpus_without_the_flag_is_unchanged(client):
    rows = client.get("/communities").json()["communities"]
    assert len(rows) == 24 and not any(r["insufficient_history"] for r in rows)
    assert sum(client.get("/summary").json()["summary"]["alert_distribution"].values()) == 24

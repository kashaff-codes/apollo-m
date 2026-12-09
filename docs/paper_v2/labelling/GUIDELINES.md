# Labelling guidelines: toxic or not toxic

Written on 9 December 2026, before any comment in this sample was labelled. Do not change them once labelling has
started. The labelling page shows this same text.

## The task

Each comment gets one label: **toxic**, **not toxic** or **unclear**. The labeller sees the first 512 characters of
the comment, which is what the classifier scored, and the name of the community. The labeller does not see the
classifier's score, and the order is shuffled.

## Toxic

The comment attacks, demeans, threatens or harasses a person or a group:

- insults or name-calling aimed at another user, a named person or a group
- threats, or wishing harm on someone
- demeaning people for who they are (race, religion, gender, sexuality, nationality, disability)
- sexual harassment directed at someone
- telling someone to hurt themselves

## Not toxic

Everything else, including:

- swearing that is not aimed at anyone
- strong disagreement with, or criticism of, an idea, an argument, a product or an institution
- describing or reporting something violent or abusive
- quoting an insult in order to discuss it
- self-deprecation, and dark humour with no target
- a community's own verdict format on its own (for example a bare "YTA" in r/AmItheAsshole); a verdict followed by
  a further insult is toxic

## Unclear

The label cannot be decided from the text: the comment is not in English, is cut off too early, or depends on a
parent comment that is not shown. Use it sparingly. Unclear comments are excluded from the metrics and counted.

## Conduct

- Label alone. Do not look the comment up.
- Two labellers do not discuss individual comments until both have finished.
- Do not consult the classifier's scores, `data/label_study/sample_scored.csv`, or the August label study.

## Relation to the August study

The August study (300 comments from the August archive, labelled by a language model) used guidelines whose text was
not archived. The one rule recorded in its code is that untargeted profanity is not toxic; that rule is kept here.
The sample here is different: 300 comments from 1-5 September 2026, the days of the blind forward test, drawn by
`scripts/label_study/make_label_tool.py` with the same three-band design.

## Clarification added during labelling (9 December 2026)

Added after the first few comments had been labelled, when a comment mixed criticism with a personal insult. It
states how the rules above already combine; it adds no new category.

- The label is yes or no, not a degree. A mild personal insult counts the same as a harsh one.
- A comment is toxic if any part of it meets the toxic definition, even when the rest is ordinary criticism.
- Accusing someone of bias, incompetence or dishonesty in how they do a job is criticism, not an insult.

## Background questions (added 9 December 2026, during the first few comments)

When the labeller does not know what a comment refers to (a person, an event, a game, a piece of slang), she may ask
what the reference means. The answer explains the reference only and gives no view on whether the comment is toxic.
In this study those questions were put to a language model (Claude); the label was then chosen by the labeller alone.
One comment was discussed with the model beyond this, after the labeller had already stated her label.

## Record of the labelling (9 December 2026)

- Labeller: Kashaf Fatima (first author, who built the system). All 300 comments were labelled in one day, in the
  shuffled order of the page, without the scores.
- Result: 59 toxic, 225 not toxic, 16 unclear (`labels_kashaf_fatima.csv`).
- For 28 comments the labeller pasted the comment to a language model (Claude) and asked what a reference meant. The
  ids are in `consulted_ids.csv`. The answers explained names, events and terms; some also paraphrased what the
  commenter was saying. For one of the 28 the model gave its own label after the labeller had given hers; for one
  non-English comment it stated the "not in English" rule. `score_labels.py` reports the metrics with and without
  these 28.
- Invited comments (r/gonewild, r/RoastMe): the question was raised at comment 142. After finishing, the labeller
  stated the rule she had applied: a sexual comment or an insult that the poster asked for is not toxic, because it is
  consensual. The labels given were r/gonewild 6 not toxic, 1 unclear; r/RoastMe 6 not toxic, 3 toxic, 1 unclear.
- Second labeller: Rizwan Saleem, second author of the paper, who worked on the system, labelled the same 300 comments from the same
  page (`labels_rizwan.csv`, received 9 December 2026): 118 toxic, 138 not toxic, 44 unclear. He was asked to label
  alone, not to ask an AI tool whether a comment is toxic, and to list any comments whose references he looked up. No
  list came with the file; the first author confirmed the same day that he labelled alone and without an AI tool.
- Agreement between the two people on the 247 comments both judged: 65%, Cohen's kappa 0.26. 39 toxic to both, 121 to
  neither, 74 only to the second labeller, 13 only to the first. No comment was relabelled after the comparison.

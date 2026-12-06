---
type: summary
---

# Grassi, Lanubile, Novielli, & Serebrenik (2023) — Towards Supporting Emotion Awareness in Retrospective Meetings

## Citation
Grassi, D., Lanubile, F., Novielli, N., & Serebrenik, A. (2023). Towards supporting emotion awareness in retrospective meetings. *Preprint, accepted at ICSE 2023 (NIER Track)*.

## Research question/purpose
To what extent does visualizing biofeedback (electrodermal activity, EDA) alongside self-reported emotions enhance the effectiveness of Agile retrospective meetings, by helping software developers recall and discuss the emotional causes of team events?

## Theoretical framework
Grounds team-level [[Emotion_Awareness|emotion awareness]] as "a key antecedent to team effectiveness" (Jordan & Ashkanasy), operationalized via dimensional emotion models: valence (pleasant/unpleasant), arousal (activation level), and dominance/control (Russell's circumplex model plus the third dimension used in prior software-engineering emotion research). Draws on affective computing evidence that EDA peaks correlate with cortisol-indexed psychological stress (Westerink et al.), and on the concept of emotional labor (Hochschild) to explain why self-report alone may under-disclose negative emotions in collaborative settings.

## Method
Design-and-evaluation study: built EmoVizPhy, a tool integrating self-reported valence/arousal/dominance (via Self-Assessment Manikin pop-ups) with EDA biometric data (Empatica E4 wristband) and logged activities, aligned on a shared timeline. Pilot study with 4 undergraduate CS capstone teams; in each team one member (experimental condition, N=4) wore the sensor and used the pop-up for two weeks during a final Sprint, while other members (control, N=13) did not. At the Sprint's end, a Mad-Sad-Glad-format retrospective meeting was run, with EmoVizPhy visualization shared only with the experimental-condition participant to aid recall while writing personal cards; a follow-up semi-structured interview captured usability feedback.

## Key findings
- All four experimental participants rated the visualization output as clear and readable, with one suggesting icon-based (rather than numeric) emotion labels.
- Three of four participants found the tool useful for recalling both positive and negative emotional episodes during the retrospective, particularly via the free-text notes attached to each self-report.
- Two participants reported the tool gave them new self-awareness insights into emotion triggers they had not expected (e.g., that creating UML diagrams was more stressful than anticipated).
- Wearing the wristband was not experienced as uncomfortable; the 30-minute pop-up interval was only mildly intrusive for one of four participants.
- The study is explicitly a preliminary proof-of-concept (N=4 in the experimental condition) rather than a confirmatory test, intended to motivate a larger-scale replication with professional developers.

## Key figures
Figure 1 is a data-visualization screenshot of the EDA signal with self-report overlays (a tool output, not a conceptual/proposed-model diagram) — not extracted per the vault's figure-selectivity convention.

## Limitations
Extremely small sample (4 experimental participants, 4 teams) and a student (not professional-developer) population, explicitly flagged by the authors as limiting generalizability and raising concern that students may under-disclose negative feelings under perceived evaluation pressure (mitigated somewhat by excluding the course lecturer from the retrospective and from emotion-data access). No control-condition comparison of retrospective quality (with vs. without the tool) was performed — only within-participant, self-reported usefulness.

## Relevance to my research


## Feeds into
[[Emotion_Awareness|Emotion Awareness]]; [[Team_Interpersonal_Emotion_Regulation|Team Interpersonal Emotion Regulation]] (complementary biometric-based approach to team affect).

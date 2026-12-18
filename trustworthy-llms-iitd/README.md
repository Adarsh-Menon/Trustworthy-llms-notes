# Trustworthy LLMs · my notes

My notes, slides and code for **Trustworthy LLMs** (ELL8299 · COL8383) by Prof. Tanmoy Chakraborty, LCS2, IIT Delhi, Jul–Nov 2026.

[Course site](https://lcs2-iitd.github.io/ELL8299-2601/lectures/) · [Course GitHub](https://github.com/lcs2-iitd/ELL8299-2601) · [YouTube playlist](https://www.youtube.com/playlist?list=PLLag4LsaGPVI) · [NPTEL version](https://nptel.ac.in/courses/ge_2604)

## How each lecture is organised
```
lectures/lec24-interpretability-i-objectives-and-motivations/
├── notes.md   date, video, slides links, readings (pre-filled) + my notes
├── slides/    the PDF for this lecture
└── code/      anything I implement from it
```
The 7 core lectures already have their slides in `slides/`. For the rest, run:
```
python scripts/fetch_slides.py --only 21,22,23
python scripts/fetch_slides.py --annotated      # every lecture, with annotated slides
```

## Progress
Priority: **core** first (week of Dec 21), **optional** if time allows, **skip** because ARENA covers it, **later** after March.
On YouTube, lectures 25 and 26 have swapped titles; follow the playlist order.

| # | Lecture | Date | Priority | Status |
|---|---|---|---|---|
| 01 | [Course Introduction](lectures/lec01-course-introduction/notes.md) | July 23, 2026 | later | todo |
| 02 | [Introduction to Language Models and Neural Language Models](lectures/lec02-introduction-to-language-models-and-neural/notes.md) | July 27, 2026 | skip (ARENA 1.1 covers it) | todo |
| 03 | [Introduction to Transformers - I](lectures/lec03-introduction-to-transformers-i/notes.md) | July 30, 2026 | skip (ARENA 1.1 covers it) | todo |
| 04 | [Introduction to Transformers - II](lectures/lec04-introduction-to-transformers-ii/notes.md) | August 03, 2026 | skip (ARENA 1.1 covers it) | todo |
| 05 | [Introduction to Transformers - III](lectures/lec05-introduction-to-transformers-iii/notes.md) | August 06, 2026 | skip (ARENA 1.1 covers it) | todo |
| 06 | [Privacy - I: Introduction to Privacy and Text Sanitization](lectures/lec06-privacy-i-introduction-to-privacy-and-text/notes.md) | August 10, 2026 | later | todo |
| 07 | [Privacy - II: Privacy Attacks in LLMs](lectures/lec07-privacy-ii-privacy-attacks-in-llms/notes.md) | August 13, 2026 | later | todo |
| 08 | [Privacy - III: Privacy Defenses in LLMs](lectures/lec08-privacy-iii-privacy-defenses-in-llms/notes.md) | August 17 and 20, 2026 | later | todo |
| 09 | [Security and Robustness - I: Finding and Evaluating Adversarial Inputs](lectures/lec09-security-and-robustness-i-finding-and/notes.md) | August 24, 2026 | core | todo |
| 10 | [Security and Robustness - II: Why Safety Training Fails](lectures/lec10-security-and-robustness-ii-why-safety-training/notes.md) | August 27, 2026 | core | todo |
| 11 | [Security and Robustness - III: Monitoring and Securing LLM Agents](lectures/lec11-security-and-robustness-iii-monitoring-and/notes.md) | August 31, 2026 | core | todo |
| 12 | [Bias and Fairness - I: Introduction](lectures/lec12-bias-and-fairness-i-introduction/notes.md) | September 7, 2026 | later | todo |
| 13 | [Bias and Fairness - II: Metrics](lectures/lec13-bias-and-fairness-ii-metrics/notes.md) | September 10, 2026 | later | todo |
| 14 | [Bias and Fairness - III: Mitigation](lectures/lec14-bias-and-fairness-iii-mitigation/notes.md) | September 21, 2026 | later | todo |
| 15 | [Watermarking - I](lectures/lec15-watermarking-i/notes.md) | September 24, 2026 | later | todo |
| 16 | [Watermarking - II](lectures/lec16-watermarking-ii/notes.md) | October 05, 2026 | later | todo |
| 17 | [Uncertainty in LLMs - I: Trustworthy Confidence](lectures/lec17-uncertainty-in-llms-i-trustworthy-confidence/notes.md) | October 08, 2026 | later | todo |
| 18 | [Uncertainty in LLMs - II: Semantic and Claim-Level Risk](lectures/lec18-uncertainty-in-llms-ii-semantic-and-claim-level/notes.md) | October 12, 2026 | later | todo |
| 19 | [Uncertainty in LLMs - III: Safe Non-Answering](lectures/lec19-uncertainty-in-llms-iii-safe-non-answering/notes.md) | October 15, 2026 | later | todo |
| 20 | [Uncertainty in LLMs - IV: Accountable LLM Systems](lectures/lec20-uncertainty-in-llms-iv-accountable-llm-systems/notes.md) | October 19, 2026 | later | todo |
| 21 | [Hallucination in LLMs - I: Why LLMs Hallucinate?](lectures/lec21-hallucination-in-llms-i-why-llms-hallucinate/notes.md) | October 22, 2026 | optional | todo |
| 22 | [Hallucination in LLMs - II: How much do LLMs Hallucinate?](lectures/lec22-hallucination-in-llms-ii-how-much-do-llms/notes.md) | October 26, 2026 | optional | todo |
| 23 | [Hallucination in LLMs - III: What can we do?](lectures/lec23-hallucination-in-llms-iii-what-can-we-do/notes.md) | October 29, 2026 | optional | todo |
| 24 | [Interpretability - I: Objectives and Motivations](lectures/lec24-interpretability-i-objectives-and-motivations/notes.md) | November 02, 2026 | core | in progress |
| 25 | [Interpretability - II: Objectives and Motivations](lectures/lec25-interpretability-ii-objectives-and-motivations/notes.md) | November 05, 2026 | core | todo |
| 26 | [Interpretability - III: Circuits in LLMs](lectures/lec26-interpretability-iii-circuits-in-llms/notes.md) | November 12, 2026 | core | todo |
| 27 | [Interpretability - IV: Causal Abstraction](lectures/lec27-interpretability-iv-causal-abstraction/notes.md) | November 16, 2026 | core | todo |
| 28 | [Wrap Up](lectures/lec28-wrap-up/notes.md) | November 16, 2026 | later | todo |

## After each lecture
1. Fill in its `notes.md` and change Status there and in the table above.
2. Add one line to `log.md`.
3. Commit and push:
```
git add -A
git commit -m "lec24: notes"
git push
```

## Slides and copyright
The slides belong to the course. In a public repo they stay local (see `.gitignore`) and the notes link to the course's own GitHub copy. In a private repo you can commit them.

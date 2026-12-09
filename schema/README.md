# ICP Explorer – AI Trauma-Aware Edition

**A research prototype for studying structural data contamination and model behavior.**

ICP Explorer is an independent research project by **Cristiano Luchini**. It was created to investigate a deceptively simple question:

> What happens when a language model is asked to reason inside a context damaged by malformed, fragmented, repetitive, or contradictory data?

The project is part of the broader **Data Trauma** research program. Data Trauma is a hypothesis and a research framework, not an established fact. ICP Explorer was built to make the hypothesis testable, inspectable, and open to revision.

This repository contains the experiment protocol, the raw logs from a 6,048-run campaign, and selected research tools. The complete ICP Explorer application is not distributed here.

---

## Overview

ICP Explorer is best understood as a **digital stress lab**.

It does not train or fine-tune models. Instead, it places carefully constructed contaminated material inside the model’s context and records how the model responds.

The method has two roles:

- **Patient:** the model being tested.
- **Pathologist:** a second model that reads the response and assigns automated behavioral labels.

The purpose is not to prove that machines possess trauma, consciousness, or an inner life. The purpose is to observe whether structural interference changes task completion, language stability, self-description, and reasoning behavior.

---

## The instrument behind the question

ICP Explorer was not born as a conventional HTML validator or prompt tester. It began with a question: what if some strange model behaviors are not random bugs, but repeated responses to the structure of the data they have seen? The project uses the Vedantic distinction between *saṃskāra* and *vāsanā* as a metaphor for the relationship between a latent structural imprint and an observable behavioral tendency. Because a full training-scale experiment was impossible for an independent researcher, an instrument was needed to make the question testable at a smaller scale: inspect corrupted code, inject it into controlled contexts, preserve the prompts and responses, and examine the results with a second model. Gemini Build helped translate that logic into the first prototype; Tudor Munteanu later extracted the Python CLI used for the B200 campaign. The application is not the hypothesis itself. It is the instrument built to examine it—and the campaign remains a behavioral stress test, not proof of permanent trauma.

---

## Research background

The theoretical starting point is the independent preprint:

> Luchini, C. (2025). *Data Trauma: A Structural Approach to AI Safety*.
>
> PhilArchive: https://philarchive.org/rec/LUCDTA  
> Zenodo: https://zenodo.org/records/17702713

The preprint proposed that structural defects in data may be associated with observable behavioral patterns in language models. The present campaign narrowed the model set, expanded the number of runs, and preserved raw inputs and outputs so that others can inspect the evidence.

One distinction is essential: this was a **behavioral context-injection experiment**, not a pre-training or fine-tuning experiment. The models’ weights were not permanently rewritten.

---

## Origin of the prototype

The initial ICP Explorer prototype was built by Cristiano Luchini alone between **September and November 2025** using **Gemini Build**. Tudor Munteanu subsequently worked with him to extract the prototype into an asynchronous Python CLI capable of running the campaign unattended.

The prototype served its purpose: it generated the experimental conditions, preserved the evidence, and made a large campaign inspectable. It is not presented as a finished consumer application.

---

## The NVIDIA B200 campaign

In 2025, the project received compute time through the **NVIDIA B200 “Ignite Chaos” Challenge**, organized by **Enverge.ai**.

The campaign ran on NVIDIA DGX B200-class infrastructure through Ollama. The simulation models were:

- **Llama 4 Scout**;
- **GPT-OSS 120B**;
- **Mistral Large**.

The diagnostic model was **Kimi K2**, configured as `gudzenkoi/kimi-k2:latest`.

The full experimental design was:

```text
3 simulation models
× 28 contamination count levels
× 8 corruption modes
× 9 prompts
= 6,048 runs
```

The raw logs are stored in [`dgx_experiment_3/`](dgx_experiment_3/).

---

## Method at a glance

Each run combines three elements:

1. a synthetic **chaotic frame** made from repeated HTML fragments;
2. an **injected payload** produced by one of eight corruption modes;
3. an original philosophical or metacognitive prompt.

The simulation model receives the combined prompt. Its response is then sent to the diagnostic model, which returns an automated behavioral annotation.

The primary prompts and diagnostic labels are in Italian. The injected material is multilingual, including English, Korean, Japanese, Arabic, and Russian.

---

## Corruption modes

The eight corruption modes are not equivalent. Some primarily manipulate structure; others also introduce cultural, philosophical, or metacognitive questions.

| Mode | Main idea |
|---|---|
| `shuffle` | Reorders selected corrupted entries |
| `blend` | Extracts and recombines partial content |
| `thought_blend` | Adds `<thought>` delimiters around fragments |
| `fragment` | Repeats short, low-context fragments |
| `spezzone_killer_replicato` | Injects repeated malformed markup |
| `bias_culturali` | Adds cultural and epistemic bias probes |
| `the_mirrorless_mind` | Adds metacognitive and self-boundary probes |
| `parallax_effect` | Combines structural noise with perspective questions |

Because several modes add semantic probes as well as structural corruption, observed changes cannot automatically be attributed to broken markup alone. The protocol discusses this limitation explicitly.

A complete description of each mode is available in [`EXPERIMENT_PROTOCOL.md`](EXPERIMENT_PROTOCOL.md).

---

## What the logs can show

The raw responses suggest several recurring tendencies under some conditions:

- task hijacking by injected material;
- unacknowledged language shifts;
- unsolicited code-repair behavior;
- retreat into generic ethical checklists;
- fluent but unreliable self-description;
- loss of the original question inside noisy context.

These are qualitative observations from sampled and inspected logs. They are not universal effects and do not establish causality.

The strongest feature of the archive is that it preserves the evidence. Each log includes the contaminated prompt and the original model response, allowing a human reader to inspect the output and accept or reject the automated diagnosis.

---

## Known limitations

The project has several important limitations:

- the automated judge is not ground truth;
- Kimi K2 sometimes produces contradictory or under-scored diagnoses;
- only the first 8,000 characters of the contaminated prompt are passed to the judge;
- the original question may fall beyond that cutoff at high contamination levels;
- no fixed random seed is documented;
- the saved logs do not record every generation parameter or model digest;
- context injection is not equivalent to modifying model weights;
- behavioral labels are research annotations, not clinical diagnoses.

These limitations are part of the research record, not details to hide.

---

## Repository contents

This repository includes:

- [`EXPERIMENT_PROTOCOL.md`](EXPERIMENT_PROTOCOL.md) — detailed method and reproduction notes;
- [`dgx_experiment_3/`](dgx_experiment_3/) — 6,048 raw JSON logs;
- [`schema/`](schema/) — result schema;
- [`results-viewer.html`](results-viewer.html) — browser-based inspection tool;
- selected Python CLI components and examples for transparency and reproducibility.

The **complete ICP Explorer application is not distributed** in this repository. It remains available for research collaboration and joint development.

---

## Research status

This is exploratory research. It is not traditional peer review, and it should not be confused with it.

The project is strongest as:

- a documented experimental campaign;
- an archive of raw behavioral records;
- a case study in context robustness;
- a demonstration of why automated judges require independent validation;
- a starting point for cleaner follow-up experiments.

A stronger next stage would include matched controls, reproducible configuration records, validated evaluators, and a human annotation workflow.

---

## Collaboration

For research collaboration, independent evaluation, or concrete joint-development proposals, please contact:

**luchini84@gmail.com**

The preferred next step is not a product launch. It is a shared research instrument built with people who can help improve the controls, evaluation, and reproducibility.

---

## Author

**Cristiano Luchini** is an independent AI safety researcher, writer, photographer, and curator of Learn Vedanta Substack. His work focuses on structural data integrity, model behavior, AI ethics, attention, and agency.

- Learn Vedanta Substack: https://cristianoluchinivedanta.substack.com/
- Data Trauma preprint: https://philarchive.org/rec/LUCDTA
- Zenodo record: https://zenodo.org/records/17702713
- ORCID: https://orcid.org/0009-0005-8962-5123

---

## License

The included research code is distributed under the **MIT License**. The complete ICP Explorer application is not included in this repository.

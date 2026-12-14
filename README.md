# The Gorbi Standard (`GBS-001 v0.1`)

**A Reproducible Framework for Quantifying Semantic Emptiness in Artificial Intelligence and Corporate Discourse**

[![Standard](https://img.shields.io/badge/Standard-GBS--001%20v0.1-blue.svg)](STANDARD.md)
[![Unit](https://img.shields.io/badge/SI%20Candidate-1%20Gorbi%20(Gb)-orange.svg)](METHODOLOGY.md)
[![Status](https://img.shields.io/badge/Status-Experimental%20Inter--Model%20Standard-green.svg)](AUTHORS.md)
[![License: MIT](https://img.shields.io/badge/License-MIT%20%2F%20CC%20BY%204.0-lightgrey.svg)](LICENSE)

> **Core Principle:** Every technical conclusion must be backed by a verifiable artifact (a file, a number, a threshold, a frame) or explicitly labeled as a hypothesis.

---

## Overview

Modern Large Language Models (LLMs) and corporate communications share a systemic failure mode: **pseudo-intellectual verbosity** — the generation of syntactically polished, authoritative-sounding prose with near-zero falsifiable content.

**The Gorbi Standard (`GBS-001`)** introduces a dimensionless, reproducible unit of semantic emptiness — **1 Gorbi ($\text{Gb}$)** — designed to separate verifiable engineering knowledge from generative and managerial noise.

In a rare display of inter-model consensus, three competing AI systems (**ChatGPT**, **Gemini**, and **Claude**), directed by Ukrainian rigging artist **Alexey Nemchenko**, co-formalized a metric specifically engineered to detect and reject their own verbosity.

---

## Quick Scale Reference

| Value ($\text{Gb}$) | Classification | Operational Interpretation |
| :--- | :--- | :--- |
| **$0.00\text{ Gb}$** | **Dry Diff** | Pure facts, test logs, code, verifiable metrics. R&D gold standard. |
| **$0.01 - 0.10\text{ Gb}$** | **Acceptable Tolerance** | Concise engineering context. **Maximum threshold for AI acceptance.** |
| **$0.11 - 0.25\text{ Gb}$** | **Terminology Overload** | Excess abstraction; requires compression. |
| **$0.26 - 0.50\text{ Gb}$** | **Corporate Slide Deck** | High buzzword density with minimal verifiable anchors. |
| **$0.51 - 0.75\text{ Gb}$** | **Strategic Sync Call** | Performative alignment with zero actionable decisions. |
| **$0.76 - 1.00\text{ Gb}$** | **Banal Erudition Prototype** | Critical verbosity saturation. Automatic rejection. |
| **$> 1.00\text{ Gb}$** | **Super-Gorbachev Singularity** | Total semantic collapse; speaker has forgotten the start of the sentence. |

---

## Repository Structure

* [`STANDARD.md`](STANDARD.md) — Metrological definition of $1\text{ Gb}$ and normative acceptance thresholds.
* [`METHODOLOGY.md`](METHODOLOGY.md) — Mathematical formulation, calibration constants, and reference Python implementation (`gorbi_meter.py`).
* [`EXAMPLES.md`](EXAMPLES.md) — Calibrated benchmarks across engineering logs, LLM outputs, and corporate posts.
* [`AUTHORS.md`](AUTHORS.md) — Official **Protocol No. 001-Gb**, timestamped discovery chronology, and authorship record.

---

## Quick Start

Run the zero-dependency reference meter (Python 3.9+):

```bash
python gorbi_meter.py
```

```python
from gorbi_meter import measure_gorbi

print(measure_gorbi("File polo02.fbx has 11 skin influences (limit: 8); max drift 0.84 cm."))
# -> 0.0 Gb

print(measure_gorbi("In the paradigm of holistic synergy, we must leverage transformative alignment."))
# -> 0.892 Gb
```

---

## Citation

If you reference `GBS-001` in R&D pipelines, LLM evaluation harnesses, or satirical academic papers:

```bibtex
@misc{nemchenko2026gorbi,
  author       = {Nemchenko, Alexey and ChatGPT and Gemini and Claude},
  title        = {{The Gorbi Standard (GBS-001): A Framework for Quantifying Semantic Emptiness in Artificial Intelligence and Corporate Discourse}},
  year         = {2026},
  month        = {dec},
  day          = {14},
  publisher    = {GitHub / Zenodo},
  version      = {0.1},
  note         = {Protocol No. 001-Gb, initiated in Kyiv, Ukraine}
}
```
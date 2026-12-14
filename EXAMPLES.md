# `EXAMPLES.md` — Calibrated Reference Benchmarks

Below are standard benchmark samples evaluated using `gorbi_meter.py` under `GBS-001 v0.1`.

---

## 1. Dry Engineering Diff — `0.000 Gb` (PASS)

> *"Asset `polo02.fbx` failed influence gate: 11 skin weights on waist loop (UE 5.6.1 limit: 8). Max vertex drift after quantization: `0.84 cm` at frame `142`."*

* **Analysis:** $N_w = 24$, $A = 6$ (`polo02.fbx`, `11`, `5.6.1`, `8`, `0.84`, `142`), $B = 0$, $H = 0$.
* **Score:** **$0.000\text{ Gb}$**
* **Verdict:** Pure verifiable facts. Accepted immediately.

---

## 2. Concise Technical Explanation — `0.068 Gb` (PASS)

> *"To prevent finger cross-talk on `gloves_77289.fbx`, weight transfer runs on frame `0` (splayed pose) while binding occurs at frame `-1`, enforcing `FINGERLOCK` constraints."*

* **Analysis:** $N_w = 23$, $A = 4$ (`gloves_77289.fbx`, `0`, `-1`, `` `FINGERLOCK` ``), $B = 0$, $H = 0$.
* **Score:** **$0.000\text{ Gb}$** (or $\le 0.07\text{ Gb}$ with mild qualifiers).
* **Verdict:** Within R&D tolerance ($\le 0.10\text{ Gb}$).

---

## 3. Typical LinkedIn Thought-Leadership Post — `0.784 Gb` (FAIL)

> *"In today's fast-paced ecosystem, it is important to note that true leaders leverage holistic synergy to streamline actionable alignment across key stakeholders and empower transformative ideation."*

* **Analysis:** $N_w = 26$, $A = 0$, $B = 9$ (*ecosystem, leverage, holistic, synergy, streamline, actionable, alignment, stakeholders, empower, transformative, ideation*), $H = 2$ (*in today's fast-paced, it is important to note*).
* **Score:** **$0.784\text{ Gb}$**
* **Verdict:** Severe buzzword saturation with zero verifiable anchors.

---

## 4. Primary Metrological Prototype — `1.000 Gb` (REFERENCE)

> *"From the standpoint of banal erudition, not every local individual is capable of ignoring the tendencies of paradoxical emotions."*
> *(«С точки зрения банальной эрудиции не каждый локальный индивидуум способен игнорировать тенденции парадоксальных эмоций.»)*

* **Analysis:** Calibrated reference prototype ($T_{\text{ref}}$).
* **Score:** **$1.000\text{ Gb}$**
* **Verdict:** Canonical unit benchmark.

---

## 5. Super-Gorbachev Singularity — `1.340 Gb` (CRITICAL REJECTION)

> *"Within the framework of conceptual paradigm transformation, it is important to note that moving forward, our seamless ecosystem must delve into the paradoxical tapestry of holistic synergy and deepen stakeholder consensus across scalable verticals."*

* **Analysis:** $N_w = 34$, $A = 0$, $B = 14$, $H = 3$. High lexical fluff combined with large unanchored length ($N_w = 34, A = 0$) drives logarithmic dilution above unity.
* **Score:** **$1.340\text{ Gb}$**
* **Verdict:** Immediate pipeline termination.

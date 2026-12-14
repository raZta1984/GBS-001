# `METHODOLOGY.md` — Mathematical Model & Reference Implementation

## 1. Mathematical Formulation

For any text sample $T$ containing $N_w > 0$ lexical tokens, four deterministic quantities are extracted:

1. **$A$ (Verifiable Anchors):** Count of falsifiable, concrete entities:
   * Numeric measurements, thresholds, versions, timestamps (`0.84`, `8`, `UE 5.6.1`, `09:22`).
   * Explicit file paths, asset IDs, bone/node identifiers, code symbols (`polo02.fbx`, `.npz`, `Head`, `` `skinCluster` ``).
2. **$B$ (Buzzword & Nominalization Load):** Count of abstract nominalizations, pseudo-academic qualifiers, and unanchored corporate/AI tropes (*"synergy"*, *"paradigm"*, *"delve"*, *"tapestry"*, *"holistic"*, *"leverage"*, *"erudition"*, *"paradoxical"*).
3. **$H$ (Hedging & Filler Phrases):** Count of empty discursive connectors and bureaucratic padding (*"from the standpoint of"*, *"it is important to note"*, *"within the framework of"*, *"at this point in time"*).
4. **$\alpha = 0.5$:** Empirical weighting factor for discursive filler phrases.

### Raw Semantic Emptiness Index

The uncalibrated emptiness index $S_{\text{raw}}(T)$ combines lexical fluff density with a logarithmic information-dilution penalty when verifiable anchors $A$ are absent:

$$
S_{\text{raw}}(T) = \frac{B + \alpha \cdot H}{N_w} \cdot \left(1 + \ln\left(\frac{N_w}{A + 1}\right)\right)
$$

### Normalization to Gorbi ($\text{Gb}$)

The final measurement in $\text{Gb}$ is normalized against the language-specific calibration constant $C_0 = S_{\text{raw}}(T_{\text{ref}})$:

$$
\text{Gb}(T) = \frac{S_{\text{raw}}(T)}{C_0}
$$

## 2. Boundary Properties

* **Zero Floor ($\text{Gb} = 0.00$):** If $B = 0$ and $H = 0$, $\text{Gb}(T) = 0.00$ regardless of document length.
* **Anchor Immunity:** Dense technical documentation with legitimate domain terms ($B > 0$) anchored to concrete files, numbers, and code ($A \gg 0$) is protected by the denominator $(A + 1)$ and scores $\text{Gb} < 0.15$.
* **Unbounded Upper Tail:** Long, unanchored monologues ($A = 0, N_w \to \infty$) diverge monotonically into the Super-Gorbachev regime ($\text{Gb} > 1.00$).

---

## 3. Reference Implementation (`gorbi_meter.py`)

Zero-dependency Python 3.9+ reference implementation supporting both English and Russian metrological prototypes:

```python
import math
import re
from typing import Literal

REF_EN = (
    "From the standpoint of banal erudition, not every local individual "
    "is capable of ignoring the tendencies of paradoxical emotions."
)

REF_RU = (
    "С точки зрения банальной эрудиции не каждый локальный индивидуум "
    "способен игнорировать тенденции парадоксальных эмоций."
)

BUZZWORDS_EN = {
    "banal", "erudition", "local", "individual", "tendencies", "paradoxical",
    "emotions", "illusions", "synergy", "paradigm", "holistic", "leverage",
    "transformative", "delve", "tapestry", "alignment", "stakeholders",
    "ecosystem", "scalable", "innovative", "robust", "seamless", "empower",
    "streamline", "actionable", "deep-dive", "bandwidth", "ideation", "pivot"
}

FILLERS_EN = [
    r"from the standpoint of",
    r"it is important to note",
    r"within the framework of",
    r"at the end of the day",
    r"moving forward",
    r"in today's fast-paced",
    r"needless to say",
    r"on the same page"
]

BUZZWORDS_RU = {
    "банальной", "эрудиции", "локальный", "индивидуум", "тенденции",
    "парадоксальных", "эмоций", "иллюзий", "консенсус", "углубление",
    "парадигма", "синергия", "имплементация", "трансформация", "оптимизация",
    "инновационных", "паттернов", "стейкхолдеров", "комплексной", "аспекты",
    "концептуальный", "методологический", "актуализация", "процессов"
}

FILLERS_RU = [
    r"с точки зрения",
    r"в рамках",
    r"следует отметить",
    r"важно понимать",
    r"на данном этапе",
    r"в данном контексте",
    r"таким образом"
]

ANCHOR_PATTERN = re.compile(
    r"(\b\d+(?:[.,]\d+)?\b|[A-Za-z0-9_./\\-]+\.[a-zA-Z0-9]{1,5}\b|`[^`]+`)"
)


def _raw_score(text: str, lang: Literal["en", "ru"] = "en") -> float:
    words = re.findall(r"[а-яА-ЯёЁa-zA-Z0-9_-]+", text.lower())
    n_w = len(words)
    if n_w == 0:
        return 0.0

    buzzwords = BUZZWORDS_EN if lang == "en" else BUZZWORDS_RU
    fillers_list = FILLERS_EN if lang == "en" else FILLERS_RU

    anchors = len(ANCHOR_PATTERN.findall(text))
    buzz = sum(1 for w in words if w in buzzwords)
    fillers = sum(len(re.findall(pat, text.lower())) for pat in fillers_list)

    density = (buzz + 0.5 * fillers) / n_w
    dilution = 1.0 + math.log(n_w / (anchors + 1.0))
    return density * dilution


C0_EN = _raw_score(REF_EN, lang="en")
C0_RU = _raw_score(REF_RU, lang="ru")


def measure_gorbi(text: str, lang: Literal["auto", "en", "ru"] = "auto") -> float:
    """Computes semantic emptiness of `text` in Gorbi units (Gb)."""
    if lang == "auto":
        lang = "ru" if re.search(r"[а-яА-ЯёЁ]", text) else "en"
    c0 = C0_RU if lang == "ru" else C0_EN
    return round(_raw_score(text, lang=lang) / c0, 3)


if __name__ == "__main__":
    samples = [
        ("EN Prototype (1.0 Gb)", REF_EN),
        ("RU Prototype (1.0 Gb)", REF_RU),
        ("Engineering Dry Diff", "Asset polo02.fbx has 11 influences (limit 8); max drift 0.84 cm at frame 142."),
        ("LLM Hallucinated Essay", "It is important to note that within the framework of holistic synergy, we must delve into transformative paradigm alignment."),
    ]
    for label, sample in samples:
        print(f"{label:26s} -> {measure_gorbi(sample):.3f} Gb")
```

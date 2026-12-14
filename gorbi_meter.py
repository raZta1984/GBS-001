"""
GBS-001 v0.1 — Reference Implementation of the Gorbi Meter (gorbi_meter.py)

Quantifies pseudo-intellectual semantic emptiness in AI-generated and corporate
discourse in dimensionless Gorbi units (Gb), calibrated against the canonical
1980s "banal erudition" prototype (1.000 Gb).

Protocol No. 001-Gb | December 14, 2026 | Kyiv, Ukraine
License: MIT
"""

import math
import re
from typing import Literal

# ==============================================================================
# 1. Metrological Prototypes (1.000 Gb Reference Standards)
# ==============================================================================

REF_EN = (
    "From the standpoint of banal erudition, not every local individual "
    "is capable of ignoring the tendencies of paradoxical emotions."
)

REF_RU = (
    "С точки зрения банальной эрудиции не каждый локальный индивидуум "
    "способен игнорировать тенденции парадоксальных эмоций."
)

# ==============================================================================
# 2. Lexical Dictionaries (Buzzwords & Discursive Fillers)
# ==============================================================================

# Abstract nominalizations and pseudo-academic / corporate / LLM buzzwords (B)
BUZZWORDS_EN = {
    "banal", "erudition", "local", "individual", "tendencies", "paradoxical",
    "emotions", "illusions", "synergy", "paradigm", "holistic", "leverage",
    "transformative", "delve", "tapestry", "alignment", "stakeholders",
    "ecosystem", "scalable", "innovative", "robust", "seamless", "empower",
    "streamline", "actionable", "deep-dive", "bandwidth", "ideation", "pivot"
}

# Empty discursive connectors and bureaucratic padding phrases (H)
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

# Verifiable anchors (A): numeric metrics, versions, file paths, code tokens
ANCHOR_PATTERN = re.compile(
    r"(\b\d+(?:[.,]\d+)?\b|[A-Za-z0-9_./\\-]+\.[a-zA-Z0-9]{1,5}\b|`[^`]+`)"
)

# Empirical weighting factor for discursive filler phrases
FILLER_WEIGHT_ALPHA = 0.5


# ==============================================================================
# 3. Core Scoring & Calibration Engine
# ==============================================================================

def _raw_score(text: str, lang: Literal["en", "ru"] = "en") -> float:
    """
    Computes the uncalibrated semantic emptiness index S_raw(T):
        S_raw(T) = ((B + alpha * H) / N_w) * (1 + ln(N_w / (A + 1)))

    Args:
        text: Input string to evaluate.
        lang: Language dictionary selector ('en' or 'ru').

    Returns:
        Uncalibrated raw emptiness score (float >= 0.0).
    """
    words = re.findall(r"[а-яА-ЯёЁa-zA-Z0-9_-]+", text.lower())
    n_w = len(words)
    if n_w == 0:
        return 0.0

    buzzwords = BUZZWORDS_EN if lang == "en" else BUZZWORDS_RU
    fillers_list = FILLERS_EN if lang == "en" else FILLERS_RU

    # Count verifiable anchors (A), buzzwords (B), and filler phrases (H)
    anchors = len(ANCHOR_PATTERN.findall(text))
    buzz = sum(1 for w in words if w in buzzwords)
    fillers = sum(len(re.findall(pat, text.lower())) for pat in fillers_list)

    # Fluff density scaled by logarithmic information-dilution penalty
    density = (buzz + FILLER_WEIGHT_ALPHA * fillers) / n_w
    dilution = 1.0 + math.log(n_w / (anchors + 1.0))
    return density * dilution


# Language-specific calibration constants (C0) normalizing prototypes to 1.000 Gb
C0_EN = _raw_score(REF_EN, lang="en")
C0_RU = _raw_score(REF_RU, lang="ru")


def measure_gorbi(text: str, lang: Literal["auto", "en", "ru"] = "auto") -> float:
    """
    Measures the semantic emptiness of `text` in Gorbi units (Gb).

    Args:
        text: Input text sample.
        lang: 'auto' (detects Cyrillic vs Latin), 'en', or 'ru'.

    Returns:
        Semantic emptiness score in Gb rounded to 3 decimal places.
    """
    if lang == "auto":
        lang = "ru" if re.search(r"[а-яА-ЯёЁ]", text) else "en"
    c0 = C0_RU if lang == "ru" else C0_EN
    return round(_raw_score(text, lang=lang) / c0, 3)


def classify_gorbi(score: float) -> str:
    """Returns the normative GBS-001 classification label for a Gb score."""
    if score == 0.0:
        return "PASS | Dry Diff"
    if score <= 0.10:
        return "PASS | Acceptable Tolerance"
    if score <= 0.25:
        return "WARN | Terminology Overload"
    if score <= 0.50:
        return "FAIL | Corporate Slide Deck"
    if score <= 0.75:
        return "FAIL | Strategic Sync Call"
    if score <= 1.00:
        return "FAIL | Banal Erudition Prototype"
    return "CRITICAL | Super-Gorbachev Singularity"


# ==============================================================================
# 4. CLI Benchmark Runner
# ==============================================================================

if __name__ == "__main__":
    samples = [
        ("Engineering Dry Diff", "Asset polo02.fbx has 11 influences (limit 8); max drift 0.84 cm at frame 142."),
        ("Corporate Sync Call", "In today's fast-paced ecosystem, we must leverage holistic synergy to streamline stakeholder alignment."),
        ("EN Prototype (1.0 Gb)", REF_EN),
        ("RU Prototype (1.0 Gb)", REF_RU),
        ("Super-Gorbachev State", "Within the framework of conceptual paradigm transformation, it is important to note that moving forward, our seamless ecosystem must delve into the paradoxical tapestry of holistic synergy and deepen stakeholder consensus across scalable verticals."),
    ]

    print("=" * 74)
    print("GBS-001 v0.1 — Gorbi Semantic Emptiness Meter (Protocol No. 001-Gb)")
    print("=" * 74)
    for label, sample in samples:
        score = measure_gorbi(sample)
        verdict = classify_gorbi(score)
        print(f"{label:24s} | {score:6.3f} Gb | {verdict}")
    print("=" * 74)

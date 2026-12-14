"""
GBS-001 v0.2 — Reference Implementation of the Gorbi Meter (gorbi_meter.py)

Quantifies pseudo-intellectual semantic emptiness in AI-generated and corporate
discourse in reproducible Gorbi units (Gb). Includes CLI, file, and GUI modes.
"""

import argparse
import math
import re
import sys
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

REF_UK = (
    "З точки зору банальної ерудиції не кожен локальний індивідуум "
    "здатний ігнорувати тенденції парадоксальних емоцій."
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

BUZZWORDS_UK = {
    "банальної", "ерудиції", "локальний", "індивідуум", "тенденції",
    "парадоксальних", "емоцій", "ілюзій", "консенсус", "поглиблення",
    "парадигма", "синергія", "імплементація", "трансформація", "оптимізація",
    "інноваційних", "патернів", "стейкхолдерів", "комплексної", "аспекти",
    "концептуальний", "методологічний", "актуалізація", "процесів", "екосистема"
}

FILLERS_UK = [
    r"з точки зору",
    r"в рамках",
    r"у межах",
    r"слід зазначити",
    r"важливо розуміти",
    r"на даному етапі",
    r"в даному контексті",
    r"таким чином"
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

def _analyze_components(text: str, lang: Literal["en", "ru", "uk"] = "en") -> dict:
    """Extracts word count (N_w), anchors (A), buzzwords (B), fillers (H), and raw score."""
    words = re.findall(r"[а-яА-ЯёЁіІїЇєЄґҐa-zA-Z0-9_-]+", text.lower())
    n_w = len(words)
    if n_w == 0:
        return {"n_w": 0, "anchors": 0, "buzz": 0, "fillers": 0, "raw": 0.0}

    if lang == "en":
        buzzwords, fillers_list = BUZZWORDS_EN, FILLERS_EN
    elif lang == "uk":
        buzzwords, fillers_list = BUZZWORDS_UK, FILLERS_UK
    else:
        buzzwords, fillers_list = BUZZWORDS_RU, FILLERS_RU

    anchors = len(ANCHOR_PATTERN.findall(text))
    buzz = sum(1 for w in words if w in buzzwords)
    fillers = sum(len(re.findall(pat, text.lower())) for pat in fillers_list)

    density = (buzz + FILLER_WEIGHT_ALPHA * fillers) / n_w
    dilution = 1.0 + math.log(n_w / (anchors + 1.0))
    return {
        "n_w": n_w,
        "anchors": anchors,
        "buzz": buzz,
        "fillers": fillers,
        "raw": density * dilution,
    }


def _raw_score(text: str, lang: Literal["en", "ru", "uk"] = "en") -> float:
    """Computes the uncalibrated semantic emptiness index S_raw(T)."""
    return _analyze_components(text, lang=lang)["raw"]


# Language-specific calibration constants (C0) normalizing prototypes to 1.000 Gb
C0_EN = _raw_score(REF_EN, lang="en")
C0_RU = _raw_score(REF_RU, lang="ru")
C0_UK = _raw_score(REF_UK, lang="uk")


def _detect_lang(text: str) -> Literal["en", "ru", "uk"]:
    """Auto-detects Ukrainian, Russian, or English from character set."""
    if re.search(r"[іІїЇєЄґҐ]", text):
        return "uk"
    if re.search(r"[а-яА-ЯёЁ]", text):
        return "ru"
    return "en"


def measure_gorbi(text: str, lang: Literal["auto", "en", "ru", "uk"] = "auto") -> float:
    """
    Measures the semantic emptiness of `text` in Gorbi units (Gb).

    Args:
        text: Input text sample.
        lang: 'auto', 'en', 'ru', or 'uk'.

    Returns:
        Semantic emptiness score in Gb rounded to 3 decimal places.
    """
    resolved_lang = _detect_lang(text) if lang == "auto" else lang
    c0_map = {"en": C0_EN, "ru": C0_RU, "uk": C0_UK}
    return round(_raw_score(text, lang=resolved_lang) / c0_map[resolved_lang], 3)


def inspect_gorbi(text: str, lang: Literal["auto", "en", "ru", "uk"] = "auto") -> dict:
    """Returns full diagnostic breakdown (Gb score, verdict, and N_w/A/B/H counters)."""
    resolved_lang = _detect_lang(text) if lang == "auto" else lang
    c0_map = {"en": C0_EN, "ru": C0_RU, "uk": C0_UK}
    stats = _analyze_components(text, lang=resolved_lang)
    score = round(stats["raw"] / c0_map[resolved_lang], 3)
    return {
        "score": score,
        "verdict": classify_gorbi(score),
        "lang": resolved_lang,
        **stats,
    }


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
# 4. Zero-Dependency Desktop GUI (tkinter)
# ==============================================================================

def launch_gui() -> None:
    """Launches a minimalist desktop calculator window using built-in tkinter."""
    import tkinter as tk

    root = tk.Tk()
    root.title("GBS-001 — Gorbi Meter (Gb)")
    root.geometry("680x480")
    root.configure(bg="#18181b")

    header = tk.Label(
        root,
        text="GBS-001 — Gorbi Semantic Emptiness Meter",
        font=("Segoe UI", 13, "bold"),
        bg="#18181b",
        fg="#f4f4f5",
    )
    header.pack(pady=(14, 4))

    sub = tk.Label(
        root,
        text="Paste any AI response, LinkedIn post, or meeting summary below (EN / UK / RU):",
        font=("Segoe UI", 9),
        bg="#18181b",
        fg="#a1a1aa",
    )
    sub.pack(pady=(0, 8))

    text_box = tk.Text(
        root,
        height=12,
        font=("Consolas", 10),
        bg="#27272a",
        fg="#f4f4f5",
        insertbackground="#f4f4f5",
        relief="flat",
        padx=10,
        pady=10,
        wrap="word",
    )
    text_box.pack(fill="both", expand=True, padx=16, pady=4)

    result_var = tk.StringVar(value="0.000 Gb — Ready")
    details_var = tk.StringVar(value="Words (Nw): 0 | Anchors (A): 0 | Buzzwords (B): 0 | Fillers (H): 0")

    result_label = tk.Label(
        root,
        textvariable=result_var,
        font=("Consolas", 14, "bold"),
        bg="#18181b",
        fg="#34d399",
    )
    result_label.pack(pady=(10, 2))

    details_label = tk.Label(
        root,
        textvariable=details_var,
        font=("Consolas", 9),
        bg="#18181b",
        fg="#a1a1aa",
    )
    details_label.pack(pady=(0, 10))

    def on_measure() -> None:
        raw_text = text_box.get("1.0", "end").strip()
        info = inspect_gorbi(raw_text)
        score = info["score"]
        result_var.set(f"{score:.3f} Gb — {info['verdict']}")
        details_var.set(
            f"Lang: {info['lang'].upper()} | Words (Nw): {info['n_w']} | "
            f"Anchors (A): {info['anchors']} | Buzzwords (B): {info['buzz']} | Fillers (H): {info['fillers']}"
        )
        if score <= 0.10:
            result_label.configure(fg="#34d399")
        elif score <= 0.50:
            result_label.configure(fg="#fbbf24")
        else:
            result_label.configure(fg="#f87171")

    def on_copy() -> None:
        root.clipboard_clear()
        root.clipboard_append(f"{result_var.get()} ({details_var.get()}) #GBS001")

    btn_frame = tk.Frame(root, bg="#18181b")
    btn_frame.pack(pady=(0, 14))

    measure_btn = tk.Button(
        btn_frame,
        text="Measure Gorbi (Gb)",
        command=on_measure,
        font=("Segoe UI", 10, "bold"),
        bg="#2563eb",
        fg="#ffffff",
        activebackground="#1d4ed8",
        activeforeground="#ffffff",
        relief="flat",
        padx=16,
        pady=6,
        cursor="hand2",
    )
    measure_btn.pack(side="left", padx=6)

    copy_btn = tk.Button(
        btn_frame,
        text="Copy Score",
        command=on_copy,
        font=("Segoe UI", 10),
        bg="#3f3f46",
        fg="#f4f4f5",
        activebackground="#52525b",
        activeforeground="#ffffff",
        relief="flat",
        padx=12,
        pady=6,
        cursor="hand2",
    )
    copy_btn.pack(side="left", padx=6)

    root.mainloop()


# ==============================================================================
# 5. CLI Entrypoint & Benchmark Runner
# ==============================================================================

def _print_report(text: str, lang: Literal["auto", "en", "ru", "uk"] = "auto") -> None:
    info = inspect_gorbi(text, lang=lang)
    print("=" * 74)
    print(f"Score   : {info['score']:.3f} Gb")
    print(f"Verdict : {info['verdict']}")
    print(
        f"Metrics : lang={info['lang']} | Nw={info['n_w']} | "
        f"Anchors(A)={info['anchors']} | Buzz(B)={info['buzz']} | Fillers(H)={info['fillers']}"
    )
    print("=" * 74)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="GBS-001 — Measure semantic emptiness of text in Gorbi units (Gb)."
    )
    parser.add_argument("text", nargs="*", help="Text string to evaluate directly in CLI.")
    parser.add_argument("-f", "--file", type=str, help="Path to a UTF-8 text file to evaluate.")
    parser.add_argument("--gui", action="store_true", help="Launch desktop GUI window.")
    parser.add_argument(
        "--lang",
        choices=["auto", "en", "ru", "uk"],
        default="auto",
        help="Force language dictionary (default: auto).",
    )
    args = parser.parse_args()

    if args.gui:
        launch_gui()
    elif args.file:
        with open(args.file, "r", encoding="utf-8") as fh:
            _print_report(fh.read(), lang=args.lang)
    elif args.text:
        _print_report(" ".join(args.text), lang=args.lang)
    elif not sys.stdin.isatty():
        _print_report(sys.stdin.read(), lang=args.lang)
    else:
        samples = [
            ("Engineering Dry Diff", "Asset polo02.fbx has 11 influences (limit 8); max drift 0.84 cm at frame 142."),
            ("Corporate Sync Call", "In today's fast-paced ecosystem, we must leverage holistic synergy to streamline stakeholder alignment."),
            ("EN Prototype (1.0 Gb)", REF_EN),
            ("RU Prototype (1.0 Gb)", REF_RU),
            ("UK Prototype (1.0 Gb)", REF_UK),
            ("Super-Gorbachev State", "Within the framework of conceptual paradigm transformation, it is important to note that moving forward, our seamless ecosystem must delve into the paradoxical tapestry of holistic synergy and deepen stakeholder consensus across scalable verticals."),
        ]

        print("=" * 74)
        print("GBS-001 v0.2 — Gorbi Semantic Emptiness Meter (Protocol No. 001-Gb)")
        print("=" * 74)
        for label, sample in samples:
            score = measure_gorbi(sample)
            verdict = classify_gorbi(score)
            print(f"{label:24s} | {score:6.3f} Gb | {verdict}")
        print("=" * 74)
        print('Tip: Run `python gorbi_meter.py "Your text"` or `python gorbi_meter.py --gui`')

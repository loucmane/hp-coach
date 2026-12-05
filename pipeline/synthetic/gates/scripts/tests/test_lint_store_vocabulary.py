"""Regression coverage for the reviewed learner-store vocabulary (hpf-gyo5)."""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[1]
REPO = SCRIPTS.parents[3]
sys.path.insert(0, str(SCRIPTS))

import lint_learner_output as lint  # noqa: E402


PEDAGOGICAL_SENTENCES = (
    'Och "i vissa avseenden" är hedgning som inte fångar förstärkningen i "rent av".',
    '"I vissa avseenden" är hedgning.',
)


@pytest.mark.parametrize("store", ["data/explanations", "app/public/explanations"])
def test_shipped_store_passes_default_lint(store):
    result = subprocess.run(
        [sys.executable, "-B", str(SCRIPTS / "lint_learner_output.py"), str(REPO / store)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("sentence", PEDAGOGICAL_SENTENCES)
def test_attested_pedagogical_context_passes(sentence):
    assert lint.scan_text(sentence) == []


@pytest.mark.parametrize("word", ["hedgat", "hedgning", "hedg&#110;ing"])
def test_pedagogical_context_only_exempts_its_own_occurrence(word):
    text = f"{PEDAGOGICAL_SENTENCES[1]} Detta är {word}."
    match = lint.HEDGAT.search(text)
    assert match is not None
    assert match.start() == text.rindex(word)
    assert match.group(0) == word


def test_taxonomy_and_formula_style_use_different_modes(monkeypatch):
    formula = "Dividera med pris_före_sänkning."
    taxonomy = "Det här är ett tone_misread."
    assert lint.scan_text(formula) == []
    assert [rule for rule, _ in lint.scan_text(taxonomy)] == ["L2-SNAKE"]

    monkeypatch.setattr(lint.SNAKE, "strict", True)
    assert [rule for rule, _ in lint.scan_text(formula)] == ["L2-SNAKE"]
    assert [rule for rule, _ in lint.scan_text(taxonomy)] == ["L2-SNAKE"]
    assert lint.scan_text("Följden börjar på a_1.") == []

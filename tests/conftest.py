from pathlib import Path

import pytest

from telerag.chunking import load_corpus

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def chunks():
    return load_corpus(ROOT / "corpus")

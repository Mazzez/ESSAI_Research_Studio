import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from studio import config  # noqa: E402
from studio.graphe import Graphe  # noqa: E402


@pytest.fixture(scope="session")
def g():
    return Graphe(config.GRAPHE)

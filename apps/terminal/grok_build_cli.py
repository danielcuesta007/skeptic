"""Grok Build terminal harness (rebranded Cursor). Stable Skeptic id: ``cursor``."""
import shutil

PROVIDER_ID = 'cursor'
AGENT_LABEL = 'Grok Build'
PICKER_LABEL = 'Grok Build'
BIN_CANDIDATES = ('grok', 'agent')


def executable(which=None):
    which = which or shutil.which
    for name in BIN_CANDIDATES:
        path = which(name)
        if path:
            return path
    return None
# conftest.py — pytest configuration hook
#
# The project root contains a stub __init__.py which causes pytest to treat
# the workspace folder as the ABMEcoSim package, shadowing the real package
# installed from src/ABMEcoSim.  This file runs before any test collection and
# patches sys.modules so that ABMEcoSim always resolves to the installed src
# package (registered via the editable-install .pth file in site-packages).

import sys
import importlib

# Remove stale ABMEcoSim entries that pytest may have cached from the root stub.
for _key in list(sys.modules.keys()):
    if _key == "ABMEcoSim" or _key.startswith("ABMEcoSim."):
        del sys.modules[_key]

# Re-import ABMEcoSim via the normal import machinery.  At this point the only
# ABMEcoSim visible on sys.path is the editable-install one from src/ (via
# __editable__.abmecosim-*.pth in site-packages), or src/ itself via the
# pytest pythonpath setting.
import ABMEcoSim  # noqa: E402 — must be after the cleanup above

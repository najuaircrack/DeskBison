"""Import bridge for applications written against the former Python namespace."""
from __future__ import annotations

import sys
from importlib import import_module
from importlib.abc import Loader, MetaPathFinder
from importlib.util import find_spec, spec_from_loader

import deskbison
from deskbison import *  # noqa: F403

NanoforgeConfig = deskbison.DeskBisonConfig
__all__ = [*deskbison.__all__, "NanoforgeConfig"]


class _LegacyModules(MetaPathFinder, Loader):
    """Resolve old submodule names lazily without duplicating class or registry state."""

    def find_spec(self, fullname, path=None, target=None):
        if not fullname.startswith("nanoforge.") or fullname == "nanoforge.__main__":
            return None
        spec = find_spec("deskbison." + fullname.removeprefix("nanoforge."))
        if spec is None:
            return None
        return spec_from_loader(fullname, self, is_package=spec.submodule_search_locations is not None)

    def exec_module(self, module):
        name = module.__name__
        sys.modules[name] = import_module("deskbison." + name.removeprefix("nanoforge."))


# Install only for users of the old API. Nested imports must resolve before PathFinder
# can load the same source file under a second name.
sys.meta_path.insert(0, _LegacyModules())

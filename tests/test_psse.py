import sys
import types
import unittest

from psse_sld_color import SLDColorer, get_influence_buses, initialize_psse


class FakePSSE(object):
    def __init__(self, ierr):
        self.ierr = ierr
        self.initialized = False

    def psseinit(self):
        self.initialized = True
        return self.ierr


class PSSEIntegrationTests(unittest.TestCase):
    def _replace_modules(self, modules):
        missing = object()
        original = {}
        for name, module in modules.items():
            original[name] = sys.modules.get(name, missing)
            sys.modules[name] = module
        return original, missing

    def _restore_modules(self, original, missing):
        for name, module in original.items():
            if module is missing:
                del sys.modules[name]
            else:
                sys.modules[name] = module

    def test_initialize_psse_loads_module_and_checks_return_code(self):
        psspy = FakePSSE(0)
        psse34 = types.ModuleType("psse34")
        original, missing = self._replace_modules(
            {"psse34": psse34, "psspy": psspy}
        )
        try:
            self.assertIs(initialize_psse(), psspy)
            self.assertTrue(psspy.initialized)
        finally:
            self._restore_modules(original, missing)

    def test_initialize_psse_surfaces_initialization_failure(self):
        psspy = FakePSSE(3)
        psse34 = types.ModuleType("psse34")
        original, missing = self._replace_modules(
            {"psse34": psse34, "psspy": psspy}
        )
        try:
            with self.assertRaises(RuntimeError):
                initialize_psse()
        finally:
            self._restore_modules(original, missing)

    def test_colorer_imports_sliderpy_when_not_injected(self):
        slider = types.ModuleType("sliderPy")
        original, missing = self._replace_modules({"sliderPy": slider})
        try:
            colorer = SLDColorer()
            self.assertIs(colorer._slider, slider)
        finally:
            self._restore_modules(original, missing)

    def test_topology_imports_psspy_when_not_injected(self):
        psse34 = types.ModuleType("psse34")
        psspy = types.ModuleType("psspy")
        branch_results = [(0, 2, 0, "1"), (1, 0, 0, "")]
        psspy.inibrn = lambda bus, flag: 0
        psspy.nxtbrn3 = lambda bus: branch_results.pop(0)
        original, missing = self._replace_modules(
            {"psse34": psse34, "psspy": psspy}
        )
        try:
            self.assertEqual(get_influence_buses([1], levels=1), [1, 2])
        finally:
            self._restore_modules(original, missing)


if __name__ == "__main__":
    unittest.main()

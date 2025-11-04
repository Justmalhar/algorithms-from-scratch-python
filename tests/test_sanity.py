import importlib


def test_import_package():
    # Package should import without errors.
    importlib.import_module("algorithms_from_scratch")

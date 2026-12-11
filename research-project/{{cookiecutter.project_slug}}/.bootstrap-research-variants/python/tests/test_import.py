from importlib import import_module


def test_package_is_importable():
    import_module("{{ cookiecutter.module_name }}")

from os.path import isfile
from setuptools import Extension, setup

sources = ["bindings/python/tree_sitter_blood/binding.c", "src/parser.c"]
if isfile("src/scanner.c"):
    sources.append("src/scanner.c")

setup(
    packages=["tree_sitter_blood"],
    package_dir={"tree_sitter_blood": "bindings/python/tree_sitter_blood"},
    package_data={"tree_sitter_blood": ["*.pyi", "py.typed"]},
    ext_package="tree_sitter_blood",
    ext_modules=[
        Extension(
            name="_binding",
            sources=sources,
            include_dirs=["src"],
            define_macros=[("PY_SSIZE_T_CLEAN", None), ("TREE_SITTER_HIDE_SYMBOLS", None)],
            py_limited_api=True,
        )
    ],
)

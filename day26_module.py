"""Theory of Python modules.

A module is a Python file that contains reusable definitions, such as
functions, classes, and variables. Its filename without ``.py`` is normally
its import name. For example, ``day26_module.py`` can be imported with
``import day26_module``.

Importing makes a module's definitions available to other code. Use the
module namespace (``day26_module.name``) or import a specific name
(``from day26_module import name``). Python executes top-level statements
when a module is first imported and caches the result. Related modules can
be grouped into packages, which are directories of Python modules.

The special variable ``__name__`` is the import name when a module is
imported, and ``"__main__"`` when its file is run directly. A main guard is
used for code meant to run only in the latter case:

	if __name__ == "__main__":
		print("Running as a script")
"""

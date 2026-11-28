.PHONY: clean test install

PYTHON="c:/python27/python.exe"

clean:
	$(PYTHON) -c "import os; [os.remove(os.path.join(root, name)) for base in ('psse_sld_color', 'tests', 'examples') for root, dirs, files in os.walk(base) for name in files if name.endswith('.pyc')]"

test:
	$(PYTHON) -m unittest discover -v

install:
	$(PYTHON) -m pip install .

.PHONY: test install

PYTHON="c:/python27/python.exe"

test:
	$(PYTHON) -m unittest discover -v

install:
	$(PYTHON) -m pip install .

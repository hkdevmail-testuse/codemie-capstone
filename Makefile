.PHONY: help venv install lint test package clean

PYTHON ?= python
PIP ?= $(PYTHON) -m pip
VENV_DIR ?= .venv

help:
	@echo "Targets: venv install lint test package clean"

venv:
	$(PYTHON) -m venv $(VENV_DIR)

install:
	$(PIP) install --upgrade pip
	$(PIP) install -r src/requirements.txt

lint:
	$(PIP) install ruff
	ruff check src

test:
	@echo "No tests configured"

package:
	$(PYTHON) scripts/build.py

clean:
	rmdir /s /q dist 2>nul || exit 0

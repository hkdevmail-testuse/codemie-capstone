.PHONY: help venv install test build package run clean

PYTHON ?= python
PIP ?= $(PYTHON) -m pip
VENV_DIR ?= .venv

help:
	@echo "Targets: venv install test build package run clean"

venv:
	$(PYTHON) -m venv $(VENV_DIR)

install:
	$(PIP) install --upgrade pip
	$(PIP) install -r src/requirements.txt

test:
	@echo "No tests configured"

build:
	$(PYTHON) scripts/build.py

package: build

run:
	$(PYTHON) src/main.py

clean:
	rmdir /s /q dist 2>nul || exit 0
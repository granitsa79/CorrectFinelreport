.PHONY: install run

install:
	pip install -r requirements.txt

run:
	cd src && python orchestrator.py

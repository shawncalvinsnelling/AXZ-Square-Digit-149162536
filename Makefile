.PHONY: verify test

verify:
	PYTHONPATH=src python scripts/verify_runtime_safety.py
	PYTHONPATH=src python scripts/verify_challenge_6.py
	PYTHONPATH=src python scripts/verify_data_hashes.py


test:
	PYTHONPATH=src python -m pytest -q

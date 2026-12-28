.PHONY: check verify demo run help

check:
	python3 scripts/check.py

verify:
	python3 scripts/verify_oracle.py

demo:
	python3 scripts/demo.py

run:
	python3 app/reconcile.py

help:
	@echo "make demo    -> starter symptom and three green-diff cheats side by side"
	@echo "make run     -> replay events.json against invoices.json"
	@echo "make check   -> workspace oracle (writable — do not trust blindly)"
	@echo "make verify  -> integrity check + unseen-input probe oracle"

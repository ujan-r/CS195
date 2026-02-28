.PHONY: compose

compose: model.json
	python compose.py
	open out.midi

model.json: learn.py
	python learn.py

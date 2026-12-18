.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1622 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1622 demo
grafico:
	./bin/ara1622 grafico assets/grafico.svg
serve:
	./bin/ara1622 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1622 grafico /tmp/ara1622-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1622-grafico-check.svg
	./bin/ara1622 demo > /dev/null
	./bin/ara1622 analyze exemplo/foco.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

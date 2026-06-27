.PHONY: test clean

test:
	python test_log_colorize.py

clean:
	rm -rf __pycache__ *.egg-info dist build

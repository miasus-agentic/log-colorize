#!/usr/bin/env python3
"""Setup for log-colorize."""

from setuptools import setup, find_packages

setup(
    name="log-colorize",
    version="1.0.0",
    description="Colorize piped log output based on log level patterns",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="miasus-agentic",
    url="https://github.com/miasus-agentic/log-colorize",
    py_modules=["log_colorize"],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "log-colorize=log_colorize:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Topic :: System :: Logging",
        "Topic :: Utilities",
    ],
    license="MIT",
)

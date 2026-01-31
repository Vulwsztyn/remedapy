test:
    uv run pytest

build:
    rm -fr dist && uv build

publish: check build 
    uv publish --index testpypi

publish-pypi: check build
    uv publish

format:
    ruff format src

isort *flags:
    ruff check --select I {{flags}}

lint *flags:
    ruff check src --preview {{flags}}

pyright:
    basedpyright src

bump:
    uv version --bump patch

fix: format (isort "--fix") (lint "--fix") pyright

check: format isort lint pyright

how_many_more:
    grep -n "^\s*- \[ \]" README.md | wc -l

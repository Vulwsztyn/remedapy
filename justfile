test2:
    uv run pytest

fixtest: fix test

test:
    uv run pytest --cov src/remedapy --cov-report=term-missing --cov-fail-under=100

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

typos *flags:
    typos {{flags}}

fix: typos format (isort "--fix") (lint "--fix") pyright 

check: format isort lint pyright

how_many_more:
    uv run python -c "exec(open('./src/tests/test_doctest.py').read()); print(len(NOT_DOCSTRINGED))"

how_many_more_old:
    grep -n "^\s*- \[ \]" README.md | wc -l

generate_readme:
    uv run python readme_generation/generate.py
    markdownlint-cli2 "**/*.md" --fix

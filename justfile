test:
    pytest

build:
    rm -fr dist && uv build

publish: test isort lint build 
    uv publish --index testpypi

publish-pypi: test isort lint build
    uv publish

format:
    ruff format src

isort *flags:
    ruff check --select I {{flags}}

lint *flags:
    ruff check src --preview {{flags}}

bump:
    uv version --bump patch
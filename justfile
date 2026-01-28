test:
    pytest

publish:
    rm -fr dist && uv build && uv publish --index testpypi

publish-pypi:
    rm -fr dist && uv build && uv publish

format:
    ruff format src

isort *flags:
    ruff check --select I {{flags}}

lint *flags:
    ruff check src --preview {{flags}}

bump:
    uv version --bump patch
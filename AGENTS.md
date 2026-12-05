# Mathdoku OCR

## Project Goal

Read a Mathdoku puzzle screenshot into a YAML puzzle spec. The spec is the input of `mathdoku-interactive-solver` (https://github.com/mnaoumov/mathdoku-interactive-solver), which solves it step by step; that repo was split from this one, and this repo keeps the OCR's history.

## Key Files

- `ocr_mathdoku.py` - OCR: OpenCV finds the grid, the size and the cage boundaries; Tesseract reads each cage label. `ocr_mathdoku(path)` returns the spec as a dict; the CLI writes it as YAML next to the image.
- `puzzle.schema.json` - JSON Schema (draft 2020-12) of the puzzle YAML, the contract with the solver. This copy is canonical (its `$id` is its raw GitHub URL); the solver keeps an identical copy.
- `tests/test_ocr.py` - runs the OCR on every screenshot in `tests/fixtures/` and compares it with the expected YAML; also checks the OCR result against the schema.
- `tests/test_schema.py` - checks every fixture YAML against the schema, and the schema against bad specs. Needs no Tesseract.
- `tests/fixtures/` - screenshots with their expected YAML.

## Commands

- Run OCR: `uv run python ocr_mathdoku.py screenshot.png` (`--debug` saves debug images)
- Tests: `uv run pytest` (all fixtures run the OCR, which takes minutes); `uv run pytest tests/test_schema.py` for the schema only.

## The puzzle YAML contract

- The OCR normalizes every operator variant (Unicode minus, times sign, division sign) to `+`, `-`, `x`, `/` before writing.
- It writes `difficulty: "?"`, because the screenshot does not show it.
- A change to the format changes `puzzle.schema.json` here AND its copy in `mathdoku-interactive-solver`, in the same sitting; the solver's samples are copies of `tests/fixtures/*.yaml`.

## Conventions

- `.editorconfig`: LF line endings, UTF-8; 4-space indent in Python, 2 elsewhere.
- YAML fixtures go in `tests/fixtures/`, each beside the screenshot it was read from.

## Documentation

After every confirmed change, keep this file and `README.md` in sync with the current design.

## Filing an issue (for AI agents and humans)

Open issues through the [issue forms](https://github.com/mnaoumov/mathdoku-ocr/issues/new/choose), not as blank issues.

Filing from the CLI or the API (`gh issue create --body`, or an AI agent filing for you) skips the form, and `gh issue create --template` cannot load an issue form. In that case, open the matching form in [`.github/ISSUE_TEMPLATE/`](https://github.com/mnaoumov/mathdoku-ocr/tree/HEAD/.github/ISSUE_TEMPLATE), copy every field as a `### <label>` heading in the form's order, and fill in each one. Always state the version you used and your operating system.

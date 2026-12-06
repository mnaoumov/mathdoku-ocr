# Mathdoku OCR

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-ffdd00?logo=buy-me-a-coffee&logoColor=black)](https://www.buymeacoffee.com/mnaoumov) [![License](https://img.shields.io/github/license/mnaoumov/mathdoku-ocr)](https://github.com/mnaoumov/mathdoku-ocr/blob/main/LICENSE)

Read a [Mathdoku](https://www.mathdoku.com/) puzzle screenshot into a YAML puzzle spec: the grid size, every cage with its cells, target and operator, and whether the puzzle shows operators.

The spec is the input of [`mathdoku-interactive-solver`](https://github.com/mnaoumov/mathdoku-interactive-solver), which solves the puzzle step by step and presents the solve as slides.

## Prerequisites

1. [uv](https://docs.astral.sh/uv/) and Python 3.10 or later.
2. [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) on the `PATH`.

`uv run` installs the Python dependencies (OpenCV, NumPy, pytesseract, PyYAML) on first use.

## Usage

```bash
uv run python ocr_mathdoku.py screenshot.png
```

This writes `screenshot.yaml` next to the image. Pass `--debug` to save debug images. The OCR cannot read the difficulty, so it writes `difficulty: '?'` for you to fill in.

## Puzzle YAML

```yaml
size: 5
difficulty: 3
hasOperators: true
cages:
- cells: [A1, B1, B2]
  value: 7
  op: +
- cells: [C1, D1]
  value: 2
  op: /
```

1. `size`: the grid size, from 4 to 9.
2. `difficulty`: the difficulty rating.
3. `hasOperators`: whether the puzzle shows its operators. When it is `false`, the multi-cell cages carry no `op`.
4. `cages`: the cages, each with its cells, its target value and its operator (`+`, `-`, `x` or `/`). A single-cell cage has no operator.
5. `title` and `meta` (optional): the slide title and subtitle, which the solver uses.

A cell is named by its column letter and row number, so `A1` is column A, row 1.

[`puzzle.schema.json`](puzzle.schema.json) is the written contract for this format, as a JSON Schema. This copy is the canonical one: `mathdoku-interactive-solver` keeps an identical copy and tests its samples against it, and the tests here check every fixture and every OCR result against it. A change to the format changes both copies.

## Development

```bash
uv run pytest
```

The tests run the OCR on every screenshot in `tests/fixtures/` and compare the result with the expected YAML beside it. `tests/test_schema.py` checks the fixtures against the schema and needs no Tesseract.

## Project structure

```
ocr_mathdoku.py      Screenshot -> puzzle YAML (OpenCV + Tesseract)
puzzle.schema.json   JSON Schema of the puzzle YAML
tests/               OCR and schema tests
tests/fixtures/      Screenshots with their expected YAML
```

## See also

| Tool | Features | How Mathdoku OCR differs |
| --- | --- | --- |
| [`calcudoku`](https://github.com/orottier/calcudoku) | Reads a Calcudoku from an image with OpenCV and Tesseract; solves it | Same input; adds: grid size detection, a documented YAML output with a schema; omits: solving |
| [`kenken.gg`](https://kenken.gg/) | Solves puzzles in the browser; reads a puzzle from a photo | Reads screenshots, not photos; writes a spec file instead of solving |
| [`kenken-solver`](https://github.com/vivaansinghvi07/kenken-solver) | Reads a puzzle from an image; solves it by backtracking; writes the answer onto the image | Same input; writes a spec file for other tools; omits: solving |
| [`Mathdoku Interactive Solver`](https://github.com/mnaoumov/mathdoku-interactive-solver) (my tool) | Solves a puzzle spec step by step with an explanation per step; presents the solve as slides | Reads the screenshot that the solver's spec comes from |

Last searched for similar tools on 2026-12-03.

## Support

<!-- markdownlint-disable MD033 -->

<a href="https://www.buymeacoffee.com/mnaoumov" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me A Coffee" height="60" width="217"></a>

<!-- markdownlint-enable MD033 -->

### Filing an issue (for AI agents and humans)

Open issues through the [issue forms](https://github.com/mnaoumov/mathdoku-ocr/issues/new/choose), not as blank issues.

Filing from the CLI or the API (`gh issue create --body`, or an AI agent filing for you) skips the form, and `gh issue create --template` cannot load an issue form. In that case, open the matching form in [`.github/ISSUE_TEMPLATE/`](https://github.com/mnaoumov/mathdoku-ocr/tree/HEAD/.github/ISSUE_TEMPLATE), copy every field as a `### <label>` heading in the form's order, and fill in each one. Always state the version you used and your operating system.

## License

[MIT](LICENSE)

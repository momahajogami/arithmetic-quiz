# arithmetic-quiz

Generates single-digit arithmetic quizzes as LaTeX, compiled to PDF.

Requires Python 3 and `pdflatex` (any standard TeX distribution).

## Usage

```
python3 quiz.py [options]
```

| Option | Default | Description |
|--------|---------|-------------|
| `--ops` | `+*` | Operations: `+`, `*`, or `+*` for both |
| `--count` | `60` | Number of problems |
| `--cols` | `4` | Columns on the page |
| `--seed` | random | Integer seed for reproducibility |
| `--answers` | off | Print filled-in answers instead of blanks |
| `--title` | `Arithmetic Quiz` | Title printed at the top |
| `--out` | `quiz.tex` | Output filename |
| `--pdf` | off | Compile to PDF with `pdflatex` |

## Examples

```bash
# 60 mixed problems, compile to PDF
python3 quiz.py --pdf

# Addition only, 80 problems, 5 columns
python3 quiz.py --ops + --count 80 --cols 5 --pdf

# Reproducible quiz + matching answer key
python3 quiz.py --seed 42 --pdf
python3 quiz.py --seed 42 --answers --out key.tex --pdf
```

The `--seed` / `--answers` pair is the key feature: same seed, same problems — generate a quiz and its answer key independently.

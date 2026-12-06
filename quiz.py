#!/usr/bin/env python3
"""Generate a single-digit arithmetic quiz as a LaTeX PDF."""

import random
import argparse
import subprocess
import sys
from pathlib import Path


def make_problems(ops, count, seed=None):
    rng = random.Random(seed)
    problems = []
    for _ in range(count):
        a = rng.randint(1, 9)
        b = rng.randint(1, 9)
        op = rng.choice(ops)
        if op == '+':
            answer = a + b
        else:
            answer = a * b
        problems.append((a, op, b, answer))
    return problems


def render_latex(problems, title, cols, with_answers):
    rows_per_col = -(-len(problems) // cols)  # ceiling division

    op_symbol = {'*': r'\times', '+': '+'}

    items = []
    for a, op, b, answer in problems:
        sym = op_symbol[op]
        if with_answers:
            line = rf"${a} {sym} {b} = {answer}$"
        else:
            line = rf"${a} {sym} {b} = \underline{{\hspace{{1.2cm}}}}$"
        items.append(line)

    # pad to full grid
    while len(items) % cols != 0:
        items.append('')

    # build tabular rows
    col_spec = ' '.join(['l'] * cols)
    table_rows = []
    for i in range(0, len(items), cols):
        row = items[i:i + cols]
        table_rows.append(' & '.join(row) + r' \\[1.1ex]')

    table_body = '\n    '.join(table_rows)

    return rf"""\documentclass[12pt]{{article}}
\usepackage[margin=1in]{{geometry}}
\usepackage{{amsmath}}
\usepackage{{multicol}}
\usepackage{{array}}
\pagestyle{{empty}}

\begin{{document}}

\begin{{center}}
{{\Large\bfseries {title}}}\\[1ex]
{{\small Name:\enspace\underline{{\hspace{{6cm}}}}\quad Date:\enspace\underline{{\hspace{{3cm}}}}}}
\end{{center}}

\vspace{{1em}}

\begin{{center}}
\renewcommand{{\arraystretch}}{{1.6}}
\begin{{tabular}}{{{col_spec}}}
    {table_body}
\end{{tabular}}
\end{{center}}

\end{{document}}
"""


def main():
    parser = argparse.ArgumentParser(description='Generate an arithmetic quiz.')
    parser.add_argument('--ops', default='+*', help='Operations to include: + * or +* (default: +*)')
    parser.add_argument('--count', type=int, default=60, help='Number of problems (default: 60)')
    parser.add_argument('--cols', type=int, default=4, help='Columns on the page (default: 4)')
    parser.add_argument('--seed', type=int, default=None, help='Random seed for reproducibility')
    parser.add_argument('--answers', action='store_true', help='Print answer key instead of blanks')
    parser.add_argument('--title', default='Arithmetic Quiz', help='Quiz title')
    parser.add_argument('--out', default='quiz.tex', help='Output .tex filename (default: quiz.tex)')
    parser.add_argument('--pdf', action='store_true', help='Compile to PDF with pdflatex')
    args = parser.parse_args()

    ops = []
    if '+' in args.ops:
        ops.append('+')
    if '*' in args.ops:
        ops.append('*')
    if not ops:
        sys.exit('--ops must include at least one of + or *')

    problems = make_problems(ops, args.count, args.seed)
    tex = render_latex(problems, args.title, args.cols, args.answers)

    out = Path(args.out)
    out.write_text(tex)
    print(f'Wrote {out}')

    if args.pdf:
        result = subprocess.run(
            ['pdflatex', '-interaction=nonstopmode', str(out)],
            capture_output=True, text=True
        )
        if result.returncode != 0:
            print(result.stdout[-2000:])
            sys.exit('pdflatex failed')
        pdf = out.with_suffix('.pdf')
        print(f'Compiled {pdf}')


if __name__ == '__main__':
    main()

# Your Cat's Name and Why It's Called That: One Line

One line of plain text: the cat's name, and why it is called that.

`main.py` (Python 3, stdlib only, no network) writes the entry to
`/output/entry.txt`:

> Beans — named for his toe beans, which he plants on my face at 4 a.m. sharp every single morning.

Run it with `python3 main.py`. The program checks the gate itself
(one line, 1–280 characters, UTF-8, not only whitespace) and verifies
the written file round-trips exactly. The output directory defaults to
`/output` and can be overridden with `MAKEFUN_OUTPUT_DIR`.

"""Build a Jupyter notebook (with outputs) from a lesson .py file split on "# --- heading ---" lines.

Usage: python .github/scripts/build_notebook.py LESSON.py OUT.ipynb "Title" COLAB_URL
"""
import io, json, re, sys, contextlib

src_path, out_path, title, colab_url = sys.argv[1:5]
src = open(src_path).read()
parts = re.split(r"^# --- (.+?) ---\n", src, flags=re.M)
# parts[0] = file header; then alternating heading, code
sections = [(parts[i], parts[i + 1].strip()) for i in range(1, len(parts), 2)]

def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)}

cells = [md(
    f"# {title}\n\n"
    f"[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({colab_url})\n\n"
    "Click **Open in Colab**, then run each cell with **Shift + Enter** "
    "(or **Runtime → Run all**). You can edit any cell and run it again.\n"
)]
ns, count = {}, 0
for heading, code in sections:
    cells.append(md(f"## {heading[0].upper() + heading[1:]}"))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(code, "<cell>", "exec"), ns)
    count += 1
    cells.append({
        "cell_type": "code", "execution_count": count, "metadata": {},
        "source": code.splitlines(keepends=True),
        "outputs": [{"output_type": "stream", "name": "stdout",
                     "text": buf.getvalue().splitlines(keepends=True)}],
    })

nb = {"cells": cells, "metadata": {
        "colab": {"provenance": []},
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"}},
      "nbformat": 4, "nbformat_minor": 5}
for i, c in enumerate(nb["cells"]):
    c["id"] = f"cell-{i}"
json.dump(nb, open(out_path, "w"), indent=1, ensure_ascii=False)
open(out_path, "a").write("\n")
print(f"wrote {out_path}: {len(cells)} cells")

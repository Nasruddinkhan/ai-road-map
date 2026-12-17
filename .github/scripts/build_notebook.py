"""Build a Jupyter notebook (with outputs) from a lesson .py file split on "# --- heading ---" lines.

Usage: python .github/scripts/build_notebook.py LESSON.py OUT.ipynb "Title" COLAB_URL

Each section becomes a markdown heading + a code cell. The code is run while building so
the notebook shows real output on GitHub: printed text, and any Matplotlib charts as images.
Files a lesson writes are created in a temporary folder, not in the repo.
"""
import base64, contextlib, io, json, os, re, sys, tempfile, warnings

src_path, out_path, title, colab_url = sys.argv[1:5]
out_path = os.path.abspath(out_path)
with open(src_path) as f:
    src = f.read()
parts = re.split(r"^# --- (.+?) ---\n", src, flags=re.M)
sections = [(parts[i], parts[i + 1].strip()) for i in range(1, len(parts), 2)]

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    plt = None
warnings.filterwarnings("ignore", message=".*non-interactive.*")


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)}


cells = [md(
    f"# {title}\n\n"
    f"[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({colab_url})\n\n"
    "Click **Open in Colab**, then run each cell with **Shift + Enter** "
    "(or **Runtime → Run all**). You can edit any cell and run it again.\n"
)]
ns, count = {"__name__": "__main__"}, 0
os.chdir(tempfile.mkdtemp())
for heading, code in sections:
    cells.append(md(f"## {heading[0].upper() + heading[1:]}"))
    buf = io.StringIO()
    if plt:
        plt.close("all")
        ns_show, plt.show = plt.show, lambda *a, **k: None
    with contextlib.redirect_stdout(buf):
        exec(compile(code, "<cell>", "exec"), ns)
    count += 1
    outputs = []
    if buf.getvalue():
        outputs.append({"output_type": "stream", "name": "stdout",
                        "text": buf.getvalue().splitlines(keepends=True)})
    if plt:
        for num in plt.get_fignums():
            png = io.BytesIO()
            plt.figure(num).savefig(png, format="png", dpi=80, bbox_inches="tight")
            outputs.append({"output_type": "display_data", "metadata": {},
                            "data": {"image/png": base64.b64encode(png.getvalue()).decode(),
                                     "text/plain": ["<Figure>"]}})
        plt.close("all")
        plt.show = ns_show
    cells.append({"cell_type": "code", "execution_count": count, "metadata": {},
                  "source": code.splitlines(keepends=True), "outputs": outputs})

nb = {"cells": cells, "metadata": {
        "colab": {"provenance": []},
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"}},
      "nbformat": 4, "nbformat_minor": 5}
for i, c in enumerate(nb["cells"]):
    c["id"] = f"cell-{i}"
with open(out_path, "w") as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)
    f.write("\n")
print(f"wrote {out_path}: {len(cells)} cells")

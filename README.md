# Documentation of the YOUth EEG connectivity pipeline

This branch (`docs`) holds the source of the documentation website of the
pipeline. It contains **no pipeline code** and shares no history with the code
branches (`main`, `development`, ...). The site is published with GitHub Pages
at <https://utrechtuniversity.github.io/youth-data-eeg-analysis/>.

## Build locally

You need [uv](https://docs.astral.sh/uv/). The function index is generated from the
docstrings of the pipeline, so put a checkout (or a symlink to a checkout) of the
code in a folder called `code` here:

```bash
ln -s /path/to/code code     # a checkout of main or development
uv sync
uv run python scripts/gen_callstack.py code docs/reference/call-stack.md   # generates the call-stack page
uv run zensical serve        # preview at http://localhost:8000
uv run zensical build        # writes the site to site/
```

## Publish

Pushing to this branch triggers `.github/workflows/docs.yml`, which builds the site
and deploys it to GitHub Pages. The workflow can also be started by hand from the
Actions tab, with the code branch to build the function index from.

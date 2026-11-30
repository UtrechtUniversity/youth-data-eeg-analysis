---
icon: lucide/book-open
---

# Working on the documentation

This website is built with [Zensical](https://zensical.org/) from Markdown files.
Its source is in the **`docs` branch** of the repository. That branch contains
only the documentation: it shares no history with the code branches, so
documentation changes never end up in `main` or `development`.

## ✏️ Edit a page

Every page is a Markdown file in the `docs/` folder of the `docs` branch.

!!! important "Changes to the documentation come as pull requests"
    Documentation changes are reviewed just like changes to the code. Please
    do not push directly to the `docs` branch. Open a **pull request** to the
    `docs` branch instead, from a branch in your own fork or a branch of your
    own.

- Small changes: open the file on GitHub, choose **Edit this file**, and
  let GitHub propose the change as a pull request to the `docs` branch.
- Larger changes: follow the instructions below to preview the site on your
  computer, make your change on a new branch based on `docs`, and open a
  pull request from it.

A maintainer reviews the pull request. Once it is merged into `docs`, the
site is published automatically (see [Publishing](#publishing)).

### Writing guidelines

The readers are researchers who may have no coding background.

- Say what a step does and **why**, before how.
- Use plain words. If you need a technical term, explain it the first time or
  add it to the [Glossary](../glossary.md).
- Keep pages short, and link to other pages instead of repeating them.
- Use the settings' real names (`OPTIONS.RMCHANNELS.maxbadchans`) so that
  readers can search for them in the settings files.
- Use admonitions for warnings (`!!! warning`), tips (`!!! tip`) and notes
  (`!!! note`).

## 👀 Preview the site on your computer

You need [uv](https://docs.astral.sh/uv/) and Git.

```bash
# 1. the docs branch (as a separate folder next to the code)
git worktree add ../eegCovid-docs docs
cd ../eegCovid-docs

# 2. the code, which the function index is generated from
ln -s /path/to/the/code code        # a checkout of main or development

# 3. install and start the site
uv sync
uv run python scripts/gen_callstack.py code docs/reference/call-stack.md
uv run zensical serve
```

Open the address that is printed (normally <http://localhost:8000>). The
page updates when you save a file.

The `gen_callstack.py` command generates the [Call stack](../reference/call-stack.md) page from the code. Run it again
whenever the code changes. The page is not stored in the branch.

The `code` folder has to contain the pipeline's `functions` folder: it is
where the [Function index](../reference/function-index.md) gets its
documentation from. Without it, the rest of the site still works but the
function index is empty.

## 🚀 Publishing

Merging a pull request into the `docs` branch builds the site and publishes it
on GitHub Pages (see `.github/workflows/docs.yml`). The workflow also fetches
the pipeline code, for the function index.

Maintainers can rebuild after the code changed (for example, after a docstring
was updated) without changing the documentation, by pushing an empty commit to
the `docs` branch:

```bash
git commit --allow-empty -m "docs: rebuild"
git push
```

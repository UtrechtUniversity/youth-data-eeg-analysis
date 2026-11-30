---
icon: lucide/git-pull-request
---

# Contributing

Thank you for considering a contribution. Anyone is welcome to help: you do
not need to be a programmer to improve this pipeline.

!!! note "This section is for contributors"
    If you only want to *use* the pipeline, you do not need to read
    anything in this section.

## 🤝 Ways to help

| You can… | How |
|---|---|
| **Report a problem** | [Open an issue](https://github.com/UtrechtUniversity/youth-data-eeg-analysis/issues). Say which version you use, what you did, and copy the complete error message from MATLAB. |
| **Suggest an improvement** | Open an issue too, and describe what you would like to be able to do and why. |
| **Improve the documentation** | A confusing page, a missing explanation or a typo. Documentation changes are pull requests too. See [Working on the documentation](docs.md). |
| **Fix or extend the code** | See [Working on the code](development.md). |

## 🏁 Before you start

For anything beyond a typo, **open an issue first** and describe what you
plan to do. We can then tell you whether it fits, avoid double work and help
you get started.

## 🔀 How contributions are made

1. **Fork** the [repository](https://github.com/UtrechtUniversity/youth-data-eeg-analysis)
   on GitHub (your own copy).
2. Start a new **branch** in your fork, based on `development`, with a short
   descriptive name (for example `fix/pliEpochs` or `feat/newMetric`).
3. Make your change, and test it (see [Working on the code](development.md#testing)).
4. Open a **pull request** to the `development` branch of the main
   repository. Explain what changed and why.
5. A maintainer reviews it. Expect questions or requests for changes; this is
   normal and not a judgement.

## 🌿 Branches

| Branch | Purpose |
|---|---|
| `main` | The released version used by researchers. Changes arrive here only from `development`. |
| `development` | Release candidates that are being tested. **Pull requests go here.** |
| `feat/…`, `fix/…`, `refactor/…` | Work on features, fixes and clean-ups. |
| `docs` | Source of this website. It has no connection to the code branches. **Pull requests for the documentation go here**, and nobody pushes to it directly. |

## 💾 Commit messages

Start the message with the kind of change, then a short description in the
present tense:

| Start with | For |
|---|---|
| `feat:` | A new feature |
| `fix:` | A bug fix |
| `refactor:` | A change in how the code is built, with no change in what it does |
| `docs:` | Documentation only |
| `chore:` | Anything else, such as tidying up |

Add a `!` in front (`!feat: …`) if the change makes earlier results or
settings behave differently, so that researchers know to look at it.

## 💛 Be kind

Be respectful and patient. Many people who use this pipeline are researchers,
not software developers, and questions are welcome.

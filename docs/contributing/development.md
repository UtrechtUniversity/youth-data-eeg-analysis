---
icon: lucide/terminal
---

# Working on the code

The pipeline is written in MATLAB. This page describes how the code is
organised and the conventions we follow, so that a change fits in with the
rest.

## 🗂️ How the code is organised

- `main_script.m` is the script researchers run.
- `functions/` has everything else: the functions that implement the steps, the
  stage scripts (`preprocessingData_*`, `powerEstimates_*`, `networkMetrics_*`)
  and the settings templates (`setOptions_*.m`). The
  [Pipeline map](../reference/pipeline-map.md) shows which function runs where.
- `fieldtrip/` and `toolboxes/` hold third-party code. Do not edit them, except
  for the FieldTrip function copy that is documented in `functions/`.
- `createNewAnalysis` copies the settings templates and stage scripts into
  every new analysis folder.

### The step-and-session pattern

A step is a function that gets one `cfg` struct. It:

1. loads its input for one session (from the session's folder), or takes the
   data directly as an argument;
2. does its work;
3. saves its result in the session's folder and records its settings and the
   path of the result in the session's `Subject.mat`.

A stage script loops over all sessions for every step. A session that fails is
passed to `removingSubjects`, with a clear reason, and the loop goes on.

Settings of a step live in an `OPTIONS.<STEP>` block of a `setOptions_*.m`
file. When you add a setting to a function, add it to that block as well, with
a comment.

## 📐 Conventions

### Names

Functions are named in `camelCase` (e.g. `calculateStrength`). Files and functions have the same name.

### Docstrings

Every function starts with a docstring in
[Google style](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings)
(see the *Comments and Docstrings* section of the guide). This is what the
[function index](../reference/function-index.md) is built from:

```matlab
function data = cleanData(cfg, data, artefactdef)
% Removes artefact-ridden trials from a FieldTrip data structure.
%
% A short paragraph that says what the function does, how, and what
% happens in special cases.
%
% Args:
%     cfg.lims (struct): Rejection thresholds for artefact metrics.
%     cfg.saveData (str, optional): Whether to save the output
%         (``'yes'`` or ``'no'``). Defaults to ``'no'``.
%
% Returns:
%     data (struct): The data with the noisy trials removed.
%
% Example:
%     ```matlab
%     data = cleanData(cfg, data, artefactdef);
%     ```
```

- Describe what the code does **now**. Leave out plans and "not supported yet"
  remarks, unless the gap can break the pipeline.
- List every `cfg` field, with its type, whether it is optional, and its
  default.
- Give errors that say what is wrong and for which session, e.g.
  `"B00002_10m: input data not found"`, instead of leaving MATLAB's generic
  message.

### Settings files

A setting is one line, with a comment that starts with a tag for the kind of
value (`'string'`, `[ number ]`, `{ cell }` or `struct`) and then explains it in
plain language. Researchers read these files, so avoid jargon.

### Code that is no longer used

If a code path is valid but unused, document or fix it rather than delete it:
someone else may want to use it. Code that no longer fits the current data
structure may be retired; ask in the issue.

## 🧪 Testing

Try to test your change on a few sessions before you open a pull request:

1. Create a new analysis folder with `createNewAnalysis`, and run the stages your
   change affects.
2. Compare your results with those of the `main` version on the same sessions.
   If the results should be identical, they should be. If they should be
   different, explain how in the pull request.
3. Try the awkward cases: a session that fails a step, a recording in several
   files, a setting set to `'no'`.

Mention in your pull request what you tested, and what you could not test.

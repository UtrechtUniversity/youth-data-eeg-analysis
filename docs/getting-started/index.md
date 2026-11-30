---
icon: lucide/rocket
---

# Getting started

Setting up takes four steps. Each has its own page.

1. [**Check the requirements**](requirements.md): what you need to arrange
   yourself, such as MATLAB and the data.
2. [**Install the pipeline**](installation.md): download it, and run the checks.
3. [**Prepare your folders**](folders.md): where to put the raw data and with what structure.
4. [**Do a first run**](first-run.md): work through `main_script.m`.

!!! tip "Expect runs to take a while"
    Preprocessing reads every recording from disk, filters it and checks
    it for artefacts. For a full wave this takes hours, not minutes. We recommend trying the
    pipeline on a handful of sessions first.

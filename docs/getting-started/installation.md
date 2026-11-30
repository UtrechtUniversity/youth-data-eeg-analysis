# Installation

## ⬇️ 1. Download the pipeline

Download the pipeline from its
[GitHub repository](https://github.com/UtrechtUniversity/youth-data-eeg-analysis)
(green **Code** button, then **Download ZIP**) and unzip it to a folder on your
computer where you can find it later. Avoid folders that sync automatically
(such as OneDrive or Dropbox): the pipeline writes many large files.

Alternatively, you can *clone* the repository with Git. GitHub explains
[how to clone a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository).

!!! tip "Which version do I download?"
    The repository has several branches. `main` is the released version and
    the one you should normally use. `development` holds versions that are
    still being tested.

After unzipping, the folder looks like this:

```text
eegCovid/
├── functions/         ← all pipeline code and settings templates
├── fieldtrip/         ← FieldTrip (included)
├── toolboxes/         ← other included non-MATLAB toolboxes
├── RAW/               ← put your raw EEG data here (see next section)
├── main_script.m      ← the script you run
├── verify.m           ← checks that everything is in place
├── README.md
├── CREDITS.md
└── LICENSE
```

## ✅ 2. Check the prerequisites

1. Start MATLAB.
2. Make **the pipeline folder** the current folder (in MATLAB's file browser,
   or with `cd` followed by the folder path).
3. Open `verify.m` and press **Run**.

The script reports, with a ✓ or a ✗:

- whether your MATLAB version is recent enough;
- whether the required toolboxes are installed and licensed, and whether the
  optional Parallel Computing Toolbox is (a warning about that one is fine if you
  do not want to use parallel processing);
- whether FieldTrip loads without problems.

Fix anything marked ✗ before you continue. If you are unsure how, see
[Troubleshooting](../troubleshooting.md).

---
icon: lucide/brain-circuit
---

# 🧠 YOUth EEG Connectivity Pipeline

This pipeline preprocesses EEG recordings from the YOUth Cohort study
(Onland-Moret et al., 2020)[^1] and computes **power estimates** and
**network connectivity metrics** from them. It is built to reproduce the
connectivity analysis of van der Velde et al. (2021)[^2], who studied the
emergence of a theta social brain network in infancy, and it can be used for
the later waves of the YOUth cohort (or other datasets) as well.

You can run the pipeline in MATLAB. You do not have to be a programmer: you work
through one script, step by step, and change a few settings if you want
something to behave differently. These pages explain what each step does, so
you can decide whether the defaults suit your research question.

!!! warning "This site describes the development version"
    The pipeline is still under development. These pages follow the
    development version of the code for now. If something here does not match what
    you see in MATLAB, check which version of the pipeline you downloaded
    (see [About](about.md)).

## 🔄 What goes in, what comes out

<div class="grid cards" markdown>

-   :lucide-folder-input: **You provide**

    ---

    Raw EEG recordings (`.bdf` files for YOUth data), placed in the
    `RAW` folder.

-   :lucide-cog: **The pipeline**

    ---

    Preprocesses the recordings, removes noisy channels and stretches of
    data, then calculates power and connectivity metrics.

-   :lucide-table: **You get**

    ---

    Processed files per session (`.mat`) and spreadsheets (`.csv`) with 
    one row per session, ready for statistical analysis in your software of choice.

</div>

## 🧭 Where to start

| If you want to… | Go to |
|---|---|
| Check what you need before you begin | [Requirements](getting-started/requirements.md) |
| Run the pipeline for the first time | [Getting started](getting-started/index.md) |
| Understand what the pipeline does to your data | [Pipeline guide](pipeline/index.md) |
| Change a threshold, frequency band or region of interest, etc. | [Settings](settings.md) |
| Know what the output files contain | [Outputs](outputs.md) |
| Fix an error message | [Troubleshooting](troubleshooting.md) |
| Look up a term (epoch, PLI, referencing, etc.) | [Glossary](glossary.md) |
| Cite the pipeline or the papers behind it | [References](references.md) |
| Help improve the pipeline | [Contributing](contributing/index.md) |

## 👁️ At a glance

```mermaid
flowchart LR
    A([Raw EEG<br/>files]) --> B[Preprocessing]
    B --> C[Power estimates]
    B --> D[Connectivity PLI]
    D --> E[Network metrics]
    C --> F([power_summary.csv])
    D --> G([strength, modularity, clustering, path length, centrality,<br/> small-worldness])
    B --> H([SubjectSummary.csv])
```

These are the three overarching stages of the pipeline. 
These three stages are usually run one after the other from `main_script.m`.
Preprocessing is always needed first unless you are working on a previous analysis. 
Power estimates and network metrics are independent of each other: 
run the one you need, or both.

[^1]: Onland-Moret, N. C., Buizer-Voskamp, J. E., Albers, M. E., Brouwer, R. M., Buimer, E. E., Hessels, R. S., De Heus, R., Huijding, J., Junge, C. M., Mandl, R. C., Pas, P., Vink, M., Van Der Wal, J. J., Pol, H. E. H., & Kemner, C. (2020). The YOUth study: Rationale, design, and study procedures. Developmental Cognitive Neuroscience, 46, 100868. <https://doi.org/10.1016/j.dcn.2020.100868>

[^2]: Van der Velde, B., White, T., & Kemner, C. (2021). The emergence of a theta social brain network during infancy. NeuroImage, 240, 118298. <https://doi.org/10.1016/j.neuroimage.2021.118298>

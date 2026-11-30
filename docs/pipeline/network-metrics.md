---
icon: lucide/network
---

# Network metrics

A network metric summarises the *pattern* of all connections as one number.
The pipeline treats the channels as the **nodes** of a network and the PLI
values as the strength of the **connections** between them. Metrics are
calculated from the [PLI](connectivity.md) measure, separately for every frequency
band.

The steps are in `networkMetrics.m`, and the settings in `setOptionsNetmet.m`.

## 📈 The metrics

| Metric | In plain words | Higher values mean |
|---|---|---|
| **Strength** | The average connectivity between the channels | Stronger connections overall |
| **Small-world propensity** | How strongly the network combines tight local clusters with short routes between distant channels (Muldoon et al., 2015)[^1] | More "small-worldness" in the organisation of the brain |
| **Q modularity** | How well the network splits into groups of channels that are connected to each other more than to the rest | More clearly separated modules |
| **Clustering coefficient** | How strongly the neighbours of a channel are connected to each other | More local connectedness |
| **Path length** | How many strong connections it takes on average to get from one channel to another | Less efficient communication (longer paths). Related measures are global efficiency (higher is more efficient), eccentricity, radius and diameter. |
| **Betweenness centrality** | How often a channel lies on the shortest routes between other channels | The network relies more on a few hubs |

Several of these measures come from graph theory. Their calculation uses the
Brain Connectivity Toolbox and the Network Community Toolbox that come built into the
pipeline.

## 🧩 Levels and conditions

Each metric is reported:

- **per frequency band**;
- **for the whole network** (all channels, `Global`) and **per region of
  interest**.
- **per condition** (*NonSocial*, *Social*) and **over all epochs** (`Global`).

!!! warning "Interpreting region-level results"
    Region-level results are calculated on very small networks when using the
    YOUth cohort data. EEG was recorded using a 32-channel layout, so ROIs
    include 4 to 6 channels on average. Therefore, region-level results should
    be interpreted with caution.

## ⚖️ Weighted or binary

By default the connection strengths are used as they are (*weighted*, rescaled
to range from 0 to 1). The `edgeType` setting of modularity, clustering
coefficient, path length and betweenness centrality can be changed to
`'binary'` (connected or not).

!!! warning "Binary networks are still under development"
    There is no `'threshold'` setting yet to decide which connections count 
    as connected. Until it is added, `'binary'` does not give a meaningful 
    binary network. 

    `edgeType` is the only setting involved. For now, this is what `'binary'` does:
    
    - For clustering coefficient, path length and betweenness centrality, every
      pair of channels with a connectivity value above 0 counts as connected.
    - For modularity, the connectivity matrix is used as it is, without
      rescaling.
    - For strength and SWP, the `'binary'` option is not implemented yet.

    We recommend keeping `'weighted'` for now.

## ⚙️ Settings you may want to change

Every metric has its own block in `setOptionsNetmet.m` with mostly the same
settings:

| Setting | Meaning |
|---|---|
| `conditions` and `conditionLabels` | Trigger codes to report separately and their names |
| `computeGlobal` | Calculate for the whole network (`'yes'`/`'no'`) |
| `computeROI` | Calculate per region of interest (`'yes'`/`'no'`) |
| `ROI` | The regions of interest and their channels |
| `edgeType` | `'weighted'` or `'binary'` (see above) |
| `overwrite` | Recalculate existing results |

Path length also has `measures`, which selects the reported measures out of
`L`, `efficiency`, `eccentricity`, `radius` and `diameter`.

After each metric, a **summary** step collects the results of all sessions
into one spreadsheet. See [Outputs](../outputs.md).

[^1]: Muldoon, S. F., Bridgeford, E. W., & Bassett, D. S. (2015). Small-World Propensity in Weighted, Real-World Networks. Neurons and Cognition. <https://doi.org/10.48550/arXiv.1505.02194>

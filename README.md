# Statistics 01. Which plot for my data?

Alejandra Rougon, 2026-12-13.

Notebooks that accompany the Reproducible Bio infographic "Which plot for my
data?". They draw one plot for each type of data in the infographic, in Python
and in R, on small simulated tables.

## Open in Google Colab

- Python: https://colab.research.google.com/github/reproduciblebio/statistics_01_which_plot/blob/main/01_which_plot_python.ipynb
- R: https://colab.research.google.com/github/reproduciblebio/statistics_01_which_plot/blob/main/01_which_plot_r.ipynb

Nothing has to be installed. The cells are run in order from the first one.

## Plots

| type of data | plot | Python | R |
|---|---|---|---|
| a measurement in a few groups | dot plot, box plot | `stripplot()`, `boxplot()` | `geom_jitter()`, `geom_boxplot()` |
| the shape of one measurement | histogram, density plot | `histplot()`, `kdeplot()` | `geom_histogram()`, `geom_density()` |
| categories and counts | bar chart | `countplot()` | `geom_bar()` |
| two measurements | scatter plot, line plot | `scatterplot()`, `lineplot()` | `geom_point()`, `geom_line()` |
| many genes, many samples | heatmap, PCA plot | `clustermap()`, `PCA()` | `pheatmap()`, `prcomp()` |

## Requirements

The notebooks were tested with these versions.

| language | version | libraries |
|---|---|---|
| Python | 3.13 | seaborn 0.13.2, matplotlib 3.11.2, pandas 3.0.5, numpy 2.5.3, scikit-learn 1.9.1 |
| R | 4.3.3 | ggplot2 3.4.4, pheatmap 1.0.12 |

## Run on a computer

```bash
git clone https://github.com/reproduciblebio/statistics_01_which_plot.git
cd statistics_01_which_plot
jupyter lab
```

The notebooks read the tables from the local `data/` folder when it exists and
from this repository otherwise.

## Data

All tables are simulated and none comes from an experiment. They are written
by `00_simulate_data.py` with fixed random seeds, and described in
`data/MANIFEST.md`.

```bash
python 00_simulate_data.py
```

## Layout

```
statistics_01_which_plot/
├── README.md
├── 00_simulate_data.py
├── 01_which_plot_python.ipynb
├── 01_which_plot_r.ipynb
└── data/
    ├── MANIFEST.md
    ├── plant_height.csv
    ├── root_length.csv
    ├── disease_score.csv
    ├── leaf_growth.csv
    ├── growth_curve.csv
    └── expression.csv
```

## References

Krzywinski M, Altman N (2014) Visualizing samples with box plots. Nature
Methods 11:119-120. https://doi.org/10.1038/nmeth.2813

Weissgerber TL, Milic NM, Winham SJ, Garovic VD (2015) Beyond bar and line
graphs: time for a new data presentation paradigm. PLOS Biology 13:e1002128.
https://doi.org/10.1371/journal.pbio.1002128

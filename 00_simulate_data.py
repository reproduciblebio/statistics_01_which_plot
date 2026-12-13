# -----------------------------------------------------------------------------
# 00_simulate_data.py
# Simulate the six small tables used by the Statistics 01 notebooks.
# Author: Alejandra Rougon
# Date:   2026-12-13
# Project: Reproducible Bio, Statistics 01 (Which plot for my data?)
# -----------------------------------------------------------------------------
"""Write six simulated tables to data/ as CSV files.

The tables imitate common plant biology data: one measurement and one count in
three genotypes, one measurement in many plants, an ordinal score, two pairs of
measurements, and a small gene expression matrix. All values are simulated and
none comes from an experiment. Random seeds are fixed, so the same files are
written on every run.

Run from the repository folder:
    python 00_simulate_data.py

Inputs
    none
Outputs
    data/plant_height.csv    height and lesions per leaf, 8 plants per genotype
    data/root_length.csv     root length of 120 plants
    data/disease_score.csv   disease score (0 to 5) of 75 plants
    data/leaf_growth.csv     leaf area and dry weight of 20 plants
    data/growth_curve.csv    plant height on 8 days after sowing
    data/expression.csv      log2 expression of 40 genes in 8 samples
"""

import os

import numpy as np
import pandas as pd

# -----------------------------------------------------------------------------
# SET PARAMETERS
# -----------------------------------------------------------------------------
DATA_DIR = "data"

SEED_HEIGHT = 20261213
SEED_ROOT = 20261214
SEED_SCORE = 20261215
SEED_LEAF = 20261216
SEED_CURVE = 20261217
SEED_EXPRESSION = 20261218

PLANTS_PER_GENOTYPE = 8
N_ROOT_PLANTS = 120
SCORE_COUNTS = [6, 12, 23, 18, 11, 5]
N_LEAF_PLANTS = 20
DAYS_AFTER_SOWING = [7, 14, 21, 28, 35, 42, 49, 56]
N_GENES_UP = 15
N_GENES_DOWN = 15
N_GENES_UNCHANGED = 10

os.makedirs(DATA_DIR, exist_ok=True)

# -----------------------------------------------------------------------------
# PLANT HEIGHT AND LESIONS IN THREE GENOTYPES
# -----------------------------------------------------------------------------
# Height is a continuous measurement (normal), lesions per leaf is a count
# (Poisson). The three genotypes differ in their means.
rng = np.random.default_rng(SEED_HEIGHT)
genotypes = ["WT", "mutant_1", "mutant_2"]
height_means = [62.0, 52.0, 41.0]
height_sds = [4.0, 4.0, 5.0]
lesion_means = [3.0, 6.0, 11.0]

rows = []
for genotype, mean, sd, lesion_mean in zip(genotypes, height_means, height_sds, lesion_means):
    heights = rng.normal(mean, sd, PLANTS_PER_GENOTYPE)
    lesions = rng.poisson(lesion_mean, PLANTS_PER_GENOTYPE)
    for i in range(PLANTS_PER_GENOTYPE):
        rows.append({
            "plant_id": f"{genotype}_{i + 1:02d}",
            "genotype": genotype,
            "height_cm": round(float(heights[i]), 1),
            "lesions_per_leaf": int(lesions[i]),
        })
plant_height = pd.DataFrame(rows)
plant_height.to_csv(os.path.join(DATA_DIR, "plant_height.csv"), index=False)
print(f"plant_height.csv: {plant_height.shape[0]} rows, {plant_height.shape[1]} columns")

# -----------------------------------------------------------------------------
# ROOT LENGTH OF MANY PLANTS
# -----------------------------------------------------------------------------
# A gamma distribution gives a right-skewed shape, as in the slide.
rng = np.random.default_rng(SEED_ROOT)
root_length = pd.DataFrame({
    "plant_id": [f"plant_{i + 1:03d}" for i in range(N_ROOT_PLANTS)],
    "root_length_mm": np.round(20 + rng.gamma(6.0, 8.0, N_ROOT_PLANTS), 1),
})
root_length.to_csv(os.path.join(DATA_DIR, "root_length.csv"), index=False)
print(f"root_length.csv: {root_length.shape[0]} rows, {root_length.shape[1]} columns")

# -----------------------------------------------------------------------------
# DISEASE SCORE
# -----------------------------------------------------------------------------
# The number of plants with each score is fixed; only the order is random.
rng = np.random.default_rng(SEED_SCORE)
scores = np.repeat(np.arange(len(SCORE_COUNTS)), SCORE_COUNTS)
rng.shuffle(scores)
disease_score = pd.DataFrame({
    "plant_id": [f"plant_{i + 1:03d}" for i in range(len(scores))],
    "disease_score": scores,
})
disease_score.to_csv(os.path.join(DATA_DIR, "disease_score.csv"), index=False)
print(f"disease_score.csv: {disease_score.shape[0]} rows, {disease_score.shape[1]} columns")

# -----------------------------------------------------------------------------
# LEAF AREA AND DRY WEIGHT
# -----------------------------------------------------------------------------
# Dry weight increases with leaf area, with noise around a straight line.
rng = np.random.default_rng(SEED_LEAF)
leaf_area = rng.uniform(10.0, 60.0, N_LEAF_PLANTS)
dry_weight = 0.04 * leaf_area + rng.normal(0.0, 0.25, N_LEAF_PLANTS)
leaf_growth = pd.DataFrame({
    "plant_id": [f"plant_{i + 1:02d}" for i in range(N_LEAF_PLANTS)],
    "leaf_area_cm2": np.round(leaf_area, 1),
    "dry_weight_g": np.round(np.clip(dry_weight, 0.05, None), 2),
})
leaf_growth.to_csv(os.path.join(DATA_DIR, "leaf_growth.csv"), index=False)
print(f"leaf_growth.csv: {leaf_growth.shape[0]} rows, {leaf_growth.shape[1]} columns")

# -----------------------------------------------------------------------------
# GROWTH CURVE
# -----------------------------------------------------------------------------
# Height follows a logistic curve over time, with small measurement noise.
rng = np.random.default_rng(SEED_CURVE)
days = np.array(DAYS_AFTER_SOWING)
height = 80.0 / (1.0 + np.exp(-(days - 30.0) / 7.0)) + rng.normal(0.0, 1.0, len(days))
growth_curve = pd.DataFrame({
    "days_after_sowing": days,
    "plant_height_cm": np.round(height, 1),
})
growth_curve.to_csv(os.path.join(DATA_DIR, "growth_curve.csv"), index=False)
print(f"growth_curve.csv: {growth_curve.shape[0]} rows, {growth_curve.shape[1]} columns")

# -----------------------------------------------------------------------------
# GENE EXPRESSION MATRIX
# -----------------------------------------------------------------------------
# Rows are genes and columns are samples. One group of genes is higher in the
# treated samples, one is lower and one does not change. Rows and columns are
# written in mixed order, so that clustering has something to reorder.
rng = np.random.default_rng(SEED_EXPRESSION)
n_genes = N_GENES_UP + N_GENES_DOWN + N_GENES_UNCHANGED
samples = ["control_1", "control_2", "control_3", "control_4",
           "treated_1", "treated_2", "treated_3", "treated_4"]
is_treated = np.array([0, 0, 0, 0, 1, 1, 1, 1])
effect = np.concatenate([
    np.full(N_GENES_UP, 2.0),
    np.full(N_GENES_DOWN, -2.0),
    np.zeros(N_GENES_UNCHANGED),
])
baseline = rng.normal(8.0, 1.0, n_genes)
values = baseline[:, None] + effect[:, None] * is_treated[None, :]
values = values + rng.normal(0.0, 0.4, (n_genes, len(samples)))
expression = pd.DataFrame(
    np.round(values, 2),
    index=[f"gene_{i + 1:02d}" for i in range(n_genes)],
    columns=samples,
)
expression = expression.iloc[rng.permutation(n_genes)]
mixed_columns = ["control_1", "treated_1", "control_2", "treated_2",
                 "control_3", "treated_3", "control_4", "treated_4"]
expression = expression[mixed_columns]
expression.index.name = "gene_id"
expression.to_csv(os.path.join(DATA_DIR, "expression.csv"))
print(f"expression.csv: {expression.shape[0]} rows, {expression.shape[1]} columns")

# -----------------------------------------------------------------------------
# CHECKPOINT
# -----------------------------------------------------------------------------
# The disease scores must reproduce the fixed counts, and no table may be empty.
observed_counts = disease_score["disease_score"].value_counts().sort_index().tolist()
if observed_counts != SCORE_COUNTS:
    raise ValueError("disease_score.csv does not reproduce the fixed counts")
for table in [plant_height, root_length, disease_score, leaf_growth, growth_curve, expression]:
    if table.isna().any().any() or table.shape[0] == 0:
        raise ValueError("a simulated table is empty or has missing values")
print("six tables written to data/")

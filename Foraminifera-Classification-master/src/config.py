# -*- coding: utf-8 -*-
"""
Configuration File
描述: 这个文件包含了项目的所有全局配置，例如文件路径和常量。
      修改此文件可以轻松地将项目适配到不同的环境中。
"""

import os

# --- 关键：请在这里修改为您本地数据集的根目录！ ---
# 例如: "D:/datasets/Endless_Forams_training_set"
# 注意：路径中的斜杠最好用'/'，或者使用双反斜杠'\\'
# 我们推荐将数据集放在项目根目录下的 'data/' 文件夹中。
DATASET_ROOT_PATH = "data/Endless_Forams_training_set"


# --- 输出和结果文件夹路径 ---
# 所有生成的结果、图表和模型都会保存在这里
RESULTS_DIR = "results"
EDA_DIR = os.path.join(RESULTS_DIR, "eda")
MODELING_DIR = os.path.join(RESULTS_DIR, "modeling_comparison")
FEATURE_IMPORTANCE_DIR = os.path.join(RESULTS_DIR, "feature_importance")
HIERARCHICAL_DIR = os.path.join(RESULTS_DIR, "hierarchical_classification")
SHAP_DIR = os.path.join(RESULTS_DIR, "shap_analysis")

# --- 中间文件和断点续跑检查点 ---
CHECKPOINTS_DIR = "checkpoints"
FEATURES_CSV_PATH = os.path.join(RESULTS_DIR, "extracted_morphological_features.csv")

# --- 模型参数 ---
# 可以在这里集中管理模型的超参数
RANDOM_STATE = 42
TEST_SIZE = 0.2
N_ESTIMATORS_RF = 100 # Random Forest的树数量

# XGBoost 参数
XGB_PARAMS = {
    'eval_metric': 'mlogloss',
    'random_state': RANDOM_STATE,
    'n_jobs': -1
}

# 层次化分类中属的映射关系
GENUS_MAPPING = {
    'Trilobatus_sacculifer': 'Globigerinoides',
    'Globigerinoides_ruber_(white)': 'Globigerinoides',
    'Globigerinoides_ruber_(pink)': 'Globigerinoides',
    'Neogloboquadrina_dutertrei': 'Neogloboquadrina',
    'Neogloboquadrina_incompta': 'Neogloboquadrina',
    'Pulleniatina_obliquiloculata': 'Pulleniatina',
    'Globorotalia_menardii': 'Globorotalia',
    'Globorotalia_tumida': 'Globorotalia',
    'Orbulina_universa': 'Orbulina',
}

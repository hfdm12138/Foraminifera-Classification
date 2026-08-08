# -*- coding: utf-8 -*-
"""
主执行脚本 (Main Runner)
描述: 这是整个项目的入口点。它按顺序执行所有步骤，并支持断点续跑。
      运行此脚本将复现论文中的整个分析流程。
"""
import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb

from src.config import (
    DATASET_ROOT_PATH, RESULTS_DIR, EDA_DIR, MODELING_DIR,
    FEATURE_IMPORTANCE_DIR, HIERARCHICAL_DIR, SHAP_DIR, CHECKPOINTS_DIR
)
from src.data_handler import DataHandler
from src.model_trainer import ModelTrainer
from src.interpreter import ScientificInterpreter
from src.hierarchical_model import HierarchicalClassifier
from src.plotting import setup_plot_style

def setup_project_directories():
    """创建项目所需的文件夹结构。"""
    print("🚀 [阶段 0] 开始设置项目文件夹...")
    paths = [
        RESULTS_DIR, EDA_DIR, MODELING_DIR, FEATURE_IMPORTANCE_DIR,
        HIERARCHICAL_DIR, SHAP_DIR, CHECKPOINTS_DIR
    ]
    for path in paths:
        os.makedirs(path, exist_ok=True)
    print("✅ 文件夹创建成功。\n")

def main():
    """主函数，按顺序执行整个项目流程，并支持断点续跑。"""
    # 0. 准备工作
    setup_project_directories()
    setup_plot_style()

    # --- 定义断点文件路径 ---
    trainer_path = os.path.join(CHECKPOINTS_DIR, "trainer.joblib")
    interpretation_flag = os.path.join(CHECKPOINTS_DIR, "interpretation.flag")
    hierarchical_flag = os.path.join(CHECKPOINTS_DIR, "hierarchical.flag")
    eda_checkpoint = os.path.join(CHECKPOINTS_DIR, "eda_completed.flag")

    # --- 阶段 1: 数据处理与分析 ---
    data_handler = DataHandler(root_path=DATASET_ROOT_PATH)
    df_raw = data_handler.load_data()
    if df_raw is None or df_raw.empty:
        print("❌ 主程序终止，因为数据未能成功加载。")
        return

    df_engineered = data_handler.feature_engineering()

    if not os.path.exists(eda_checkpoint):
        df_clean = data_handler.exploratory_data_analysis()
        with open(eda_checkpoint, 'w') as f:
            f.write('done')
    else:
        print("\n⏭️  [阶段 1.3] 跳过探索性数据分析 (EDA) 绘图：找到标志文件。")
        data_handler.df.replace([float('inf'), -float('inf')], float('nan'), inplace=True)
        data_handler.df.dropna(inplace=True)
        df_clean = data_handler.df
        print("✅ 数据清理完成。")

    if df_clean is None or df_clean.empty:
        print("❌ 主程序终止，因为数据在预处理后变为空。")
        return

    # --- 阶段 2: 标准模型训练 ---
    if not os.path.exists(trainer_path):
        print("\n🔄 [阶段 2] 正在执行：标准模型训练与评估...")
        trainer = ModelTrainer(df_clean)
        if not trainer.preprocess_data():
            print("❌ 主程序终止，因为模型数据预处理失败。")
            return
        trainer.train_and_evaluate_models()
        joblib.dump(trainer, trainer_path)
        print(f"✅ 模型训练完成，状态已保存到 '{trainer_path}'")
    else:
        print(f"\n⏭️  [阶段 2] 跳过模型训练：找到已保存的模型文件 '{trainer_path}'。")
        trainer = joblib.load(trainer_path)
        print("✅ 已成功加载之前训练好的模型。")
        try:
            summary_df = pd.read_csv(f'{MODELING_DIR}/model_performance_summary.csv')
            print("\n--- 模型性能总结 (来自上次运行) ---")
            print(summary_df.to_string())
            if trainer.best_model:
                print(f"\n🏆 表现最佳的模型是: {trainer.best_model.__class__.__name__}")
        except FileNotFoundError:
            print("警告：未找到上次的模型性能总结文件。")

    # --- 阶段 3: 科学解释 ---
    if not os.path.exists(interpretation_flag):
        print("\n🔄 [阶段 3] 正在执行：科学解释...")
        if trainer.best_model:
            interpreter = ScientificInterpreter(
                model=trainer.best_model,
                feature_names=trainer.X.columns,
                class_names=trainer.le.classes_,
                X_test=trainer.X_test
            )
            interpreter.feature_importance_analysis()
            if isinstance(trainer.best_model, (RandomForestClassifier, xgb.XGBClassifier)):
                interpreter.shap_analysis()
            else:
                print("跳过SHAP分析，因为最佳模型不是基于树的模型。")
            with open(interpretation_flag, 'w') as f:
                f.write('done')
            print("✅ 科学解释完成，已创建标志文件。")
        else:
            print("❌ 无法执行科学解释，因为没有找到最佳模型。")
    else:
        print("\n⏭️  [阶段 3] 跳过科学解释：找到标志文件。")

    # --- 阶段 4: 层次化分类 ---
    if not os.path.exists(hierarchical_flag):
        print("\n🔄 [阶段 4] 正在执行：层次化分类...")
        hier_classifier = HierarchicalClassifier(df_clean, trainer.le)
        hier_classifier.run_classification()
        with open(hierarchical_flag, 'w') as f:
            f.write('done')
        print("✅ 层次化分类完成，已创建标志文件。")
    else:
        print("\n⏭️  [阶段 4] 跳过层次化分类：找到标志文件。")

    print("\n\n--- 🎉 所有步骤执行完毕 ---")
    print(f"所有结果、图表和数据均已保存到 '{RESULTS_DIR}' 文件夹中。")
    print(f"您可以删除 '{CHECKPOINTS_DIR}' 文件夹中的文件来强制程序重新运行特定阶段。")

if __name__ == '__main__':
    main()

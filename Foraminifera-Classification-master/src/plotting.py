# -*- coding: utf-8 -*-
"""
Plotting Utilities
描述: 这个文件包含了项目中所有的绘图函数。
      将绘图代码集中管理可以使得主逻辑更清晰，也方便未来统一修改图表风格。
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from tqdm import tqdm

from src.config import EDA_DIR, MODELING_DIR

def setup_plot_style():
    """设置全局的Matplotlib绘图风格和字体。"""
    plt.style.use('seaborn-paper')
    plt.rcParams['font.family'] = 'Arial'
    plt.rcParams['svg.fonttype'] = 'none'  # 使SVG中的文字可编辑

def plot_species_distribution(df):
    """绘制并保存物种分布条形图。"""
    plt.figure(figsize=(10, 8))
    sns.countplot(y=df['Species'], order=df['Species'].value_counts().index, palette='viridis')
    plt.title('Sample Distribution Across Species', fontsize=16, fontweight='bold')
    plt.xlabel('Count', fontsize=12)
    plt.ylabel('Species', fontsize=12)
    plt.tight_layout()
    plt.savefig(f'{EDA_DIR}/species_distribution.png', dpi=300)
    plt.savefig(f'{EDA_DIR}/species_distribution.svg')
    plt.close()
    print("✅ 物种分布图已保存。")

def plot_feature_correlation_heatmap(df, numeric_features):
    """绘制并保存特征相关性热力图。"""
    plt.figure(figsize=(16, 12))
    corr = df[numeric_features].corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap='coolwarm', linewidths=.5)
    plt.title('Feature Correlation Matrix', fontsize=16, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig(f'{EDA_DIR}/feature_correlation_heatmap.png', dpi=300)
    plt.savefig(f'{EDA_DIR}/feature_correlation_heatmap.svg')
    plt.close()
    print("✅ 特征相关性热力图已保存。")

def plot_feature_distributions(df, numeric_features):
    """为每个数值特征生成并保存分布直方图和箱形图。"""
    print("✅ 正在为所有数值特征生成分布图...")
    skewed_features = ['area', 'perimeter', 'convex_area', 'major_axis_length', 'minor_axis_length']

    for feature in tqdm(numeric_features, desc="绘制特征分布图"):
        # 绘制直方图
        plt.figure(figsize=(10, 6))
        ax = sns.histplot(data=df, x=feature, hue='Species', kde=True, palette='tab10')
        plt.title(f'Distribution of Feature: {feature}', fontsize=16, fontweight='bold')
        plt.xlabel(feature.replace('_', ' ').title(), fontsize=12)
        plt.ylabel('Count', fontsize=12)

        if feature in skewed_features:
            plt.xscale('log')
            plt.xlabel(f"{feature.replace('_', ' ').title()} (log scale)", fontsize=12)

        handles, labels = ax.get_legend_handles_labels()
        plt.legend(handles, labels, title='Species', bbox_to_anchor=(1.05, 1), loc='upper left', fontsize='small')
        plt.tight_layout()
        plt.savefig(f'{EDA_DIR}/hist_{feature}.png', dpi=300)
        plt.close()

        # 绘制箱形图
        plt.figure(figsize=(12, 8))
        sns.boxplot(data=df, x=feature, y='Species', palette='viridis')
        plt.title(f'Boxplot of Feature: {feature} by Species', fontsize=16, fontweight='bold')
        plt.xlabel(feature.replace('_', ' ').title(), fontsize=12)
        plt.ylabel('Species', fontsize=12)

        if feature in skewed_features:
            plt.xscale('log')
            plt.xlabel(f"{feature.replace('_', ' ').title()} (log scale)", fontsize=12)

        plt.tight_layout()
        plt.savefig(f'{EDA_DIR}/boxplot_{feature}.png', dpi=300)
        plt.close()
    print("✅ 所有特征的分布直方图和箱形图均已保存。")


def plot_confusion_matrix(cm, model_name, class_names):
    """为给定模型绘制并保存混淆矩阵。"""
    plt.figure(figsize=(15, 12))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=class_names, yticklabels=class_names)
    plt.title(f'{model_name} Confusion Matrix', fontsize=16, fontweight='bold')
    plt.ylabel('True Label', fontsize=12)
    plt.xlabel('Predicted Label', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig(f'{MODELING_DIR}/cm_{model_name.replace(" ", "_")}.png', dpi=300)
    plt.savefig(f'{MODELING_DIR}/cm_{model_name.replace(" ", "_")}.svg')
    plt.close()

def plot_classification_report(report, model_name):
    """将分类报告可视化为热力图并保存。"""
    report_df = pd.DataFrame(report).iloc[:-1, :].T
    plt.figure(figsize=(12, 10))
    sns.heatmap(report_df, annot=True, fmt=".2f", cmap="viridis")
    plt.title(f'{model_name} Classification Report', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig(f'{MODELING_DIR}/report_{model_name.replace(" ", "_")}.png', dpi=300)
    plt.savefig(f'{MODELING_DIR}/report_{model_name.replace(" ", "_")}.svg')
    plt.close()

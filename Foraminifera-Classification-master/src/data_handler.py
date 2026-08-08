# -*- coding: utf-8 -*-
"""
Data Handling and Feature Extraction
描述: 这个模块负责所有与数据相关的任务：
      1. 从图像文件中提取形态学特征。
      2. 执行特征工程，创造新的、有意义的特征。
      3. 进行探索性数据分析（EDA）。
"""

import os
import cv2
import numpy as np
import pandas as pd
from tqdm import tqdm
from skimage.measure import regionprops_table, label
from skimage.filters import threshold_otsu
from skimage.morphology import remove_small_objects

from src.config import FEATURES_CSV_PATH
from src.plotting import plot_species_distribution, plot_feature_correlation_heatmap, plot_feature_distributions


class DataHandler:
    """
    负责处理数据。核心功能是从图像文件夹中提取形态学特征，
    并将其转换为机器学习模型可以使用的表格数据（DataFrame）。
    """

    def __init__(self, root_path):
        """
        初始化函数
        :param root_path: 存储图像数据集的根目录
        """
        self.root_path = root_path
        self.features_csv_path = FEATURES_CSV_PATH
        self.df = None

    def extract_features_from_images(self):
        """
        核心函数：遍历图像文件夹，从每张图片中提取形态学特征。
        这是一个计算密集型任务，只在第一次运行时执行。
        """
        print(f"🔄 [阶段 1.1] 正在执行：从图像中提取形态学特征...")
        print(f"从根目录 '{self.root_path}' 读取数据。")

        if not os.path.isdir(self.root_path):
            print(f"❌ 错误：路径 '{self.root_path}' 不存在或不是一个文件夹。")
            print("请检查 `src/config.py` 中的 `DATASET_ROOT_PATH` 变量是否设置正确。")
            return None

        species_list = [d for d in os.listdir(self.root_path) if os.path.isdir(os.path.join(self.root_path, d))]
        if not species_list:
            print(f"❌ 错误：在 '{self.root_path}' 下没有找到任何物种文件夹。")
            return None

        print(f"共找到 {len(species_list)} 个物种。")
        all_features = []

        with tqdm(total=sum(len(os.listdir(os.path.join(self.root_path, s))) for s in species_list),
                  desc="Extracting Features") as pbar:
            for species in species_list:
                species_path = os.path.join(self.root_path, species)
                for image_name in os.listdir(species_path):
                    image_path = os.path.join(species_path, image_name)
                    try:
                        image_data = np.fromfile(image_path, dtype=np.uint8)
                        image_gray = cv2.imdecode(image_data, cv2.IMREAD_GRAYSCALE)
                        if image_gray is None:
                            pbar.update(1)
                            continue

                        thresh = threshold_otsu(image_gray)
                        binary_image = image_gray > thresh
                        if np.sum(binary_image) > binary_image.size / 2:
                            binary_image = ~binary_image

                        cleaned_image = remove_small_objects(binary_image, min_size=256)
                        labeled_image = label(cleaned_image)
                        if np.max(labeled_image) == 0:
                            pbar.update(1)
                            continue

                        properties = [
                            'label', 'area', 'perimeter', 'convex_area', 'eccentricity',
                            'equivalent_diameter', 'extent', 'major_axis_length',
                            'minor_axis_length', 'solidity', 'orientation'
                        ]
                        props_table = regionprops_table(labeled_image, properties=properties)
                        if len(props_table['area']) == 0:
                            pbar.update(1)
                            continue

                        main_object_index = np.argmax(props_table['area'])
                        features = {prop: props_table[prop][main_object_index] for prop in properties}
                        features['Species'] = species
                        features['Image'] = image_path
                        all_features.append(features)
                    except Exception as e:
                        print(f"\n处理图片 {image_path} 时出错: {e}")
                    pbar.update(1)

        if not all_features:
            print("❌ 致命错误：在所有图片中均未能成功提取任何特征。")
            return None

        feature_df = pd.DataFrame(all_features)
        feature_df.to_csv(self.features_csv_path, index=False)
        print(f"\n✅ 特征提取完成！数据已保存到 '{self.features_csv_path}'")
        return feature_df

    def load_data(self):
        """加载数据。如果特征CSV文件已存在，则直接读取，否则调用提取函数。"""
        print("📊 [阶段 1.2] 检查数据...")
        if os.path.exists(self.features_csv_path):
            print(f"⏭️  跳过特征提取：找到已存在的特征文件 '{self.features_csv_path}'，直接加载。")
            self.df = pd.read_csv(self.features_csv_path)
        else:
            self.df = self.extract_features_from_images()

        if self.df is not None and not self.df.empty:
            print("✅ 数据加载成功。")
        elif self.df is None:
            print("❌ 数据加载失败，特征提取未能返回有效数据。")
        else:
            print("❌ 数据加载完成，但数据表为空。无法继续执行。")
        return self.df

    def feature_engineering(self):
        """根据已有特征，创造新的、可能更有区分度的特征。"""
        if self.df is None or self.df.empty:
            print("❌ DataFrame未加载或为空，无法执行特征工程。")
            return self.df

        print("🔄 [阶段 1.4] 正在执行：特征工程...")
        df_engineered = self.df.copy()
        df_engineered['complexity_index'] = np.power(df_engineered['perimeter'], 2) / (df_engineered['area'] + 1e-6)
        df_engineered['elongation_factor'] = df_engineered['major_axis_length'] / (
                df_engineered['minor_axis_length'] + 1e-6)
        df_engineered['concavity_index'] = 1 - df_engineered['solidity']
        self.df = df_engineered
        print("✅ 特征工程完成。\n")
        return self.df

    def exploratory_data_analysis(self):
        """执行探索性数据分析（EDA）并保存一系列图表。"""
        if self.df is None or self.df.empty:
            print("❌ DataFrame未加载或为空，无法执行EDA。")
            return

        print("\n🔄 [阶段 1.3] 正在执行：探索性数据分析 (EDA)...")

        # 清理数据
        self.df.replace([np.inf, -np.inf], np.nan, inplace=True)
        self.df.dropna(inplace=True)
        print("✅ 数据清理完成 (Inf/NaN值已处理)。")

        df_plot = self.df.copy()
        df_plot['Species'] = df_plot['Species'].str.replace('_', ' ')

        numeric_features = df_plot.select_dtypes(include=np.number).columns.tolist()
        if 'label' in numeric_features:
            numeric_features.remove('label')

        # 绘图
        plot_species_distribution(df_plot)
        plot_feature_correlation_heatmap(df_plot, numeric_features)
        plot_feature_distributions(df_plot, numeric_features)

        print("✅ EDA绘图完成。\n")
        return self.df


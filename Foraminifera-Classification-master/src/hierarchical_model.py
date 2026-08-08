# -*- coding: utf-8 -*-
"""
Hierarchical Classifier
描述: 这个模块实现了创新的两阶段层次化分类器。
      它首先将样本分到粗粒度的“属”，然后再由专家模型进行细粒度的“种”分类。
"""

import numpy as np
import pandas as pd
from tqdm import tqdm
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

from src.config import GENUS_MAPPING, RANDOM_STATE, TEST_SIZE, N_ESTIMATORS_RF, XGB_PARAMS, HIERARCHICAL_DIR


class HierarchicalClassifier:
    """实现一个两阶段的层次化分类器。"""

    def __init__(self, df, species_label_encoder):
        self.df = df.copy()
        self.species_le = species_label_encoder
        self.df['Genus'] = self.df['Species'].map(GENUS_MAPPING).fillna('Other_Genus')

    def run_classification(self):
        """执行层次化分类的完整流程。"""
        if self.df is None or self.df.empty:
            print("❌ DataFrame为空，无法执行层次化分类。")
            return

        # --- 阶段1: 训练“属”分类器 ---
        print("\n--- 阶段1: 训练“属”分类器 ---")
        X = self.df.drop(['Image', 'Species', 'Genus', 'label'], axis=1, errors='ignore')
        genus_le = LabelEncoder()
        y_genus = genus_le.fit_transform(self.df['Genus'])

        X_train, X_test, y_genus_train, y_genus_test, df_train_indices, df_test_indices = train_test_split(
            X, y_genus, self.df.index, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y_genus)

        scaler_genus = StandardScaler().fit(X_train)
        X_train_scaled = scaler_genus.transform(X_train)
        X_test_scaled = scaler_genus.transform(X_test)

        genus_classifier = RandomForestClassifier(n_estimators=N_ESTIMATORS_RF, random_state=RANDOM_STATE, n_jobs=-1)
        genus_classifier.fit(X_train_scaled, y_genus_train)
        genus_preds = genus_classifier.predict(X_test_scaled)
        print(f"“属”级别分类器的准确率: {accuracy_score(y_genus_test, genus_preds):.4f}")

        # --- 阶段2: 训练专家模型并进行预测 ---
        print("\n--- 阶段2: 为每个“属”训练专家模型并进行预测 ---")
        species_classifiers = self._train_species_experts()

        y_species_test_true = self.species_le.transform(self.df.loc[df_test_indices, 'Species'])
        final_preds = self._predict_with_hierarchy(X, test_df_indices, genus_le.inverse_transform(genus_preds),
                                                   species_classifiers)

        # --- 生成最终报告 ---
        print("\n--- 最终层次化分类性能报告 ---")
        unique_labels = np.unique(np.concatenate((y_species_test_true, final_preds)))
        target_names = [name.replace('_', ' ') for name in self.species_le.inverse_transform(unique_labels)]

        report = classification_report(
            y_species_test_true, final_preds, labels=unique_labels, target_names=target_names, zero_division=0
        )
        print(report)

        report_path = f'{HIERARCHICAL_DIR}/hierarchical_report.txt'
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("--- Final Hierarchical Classification Performance Report ---\n")
            f.write(report)
        print(f"✅ 层次化分类报告已保存到 '{report_path}'")

    def _train_species_experts(self):
        """为每个多物种的属训练一个专家分类器。"""
        species_classifiers = {}
        for genus_name in self.df['Genus'].unique():
            df_genus = self.df[self.df['Genus'] == genus_name]
            if df_genus['Species'].nunique() <= 1:
                continue

            X_genus = df_genus.drop(['Image', 'Species', 'Genus', 'label'], axis=1, errors='ignore')
            species_le_local = LabelEncoder()
            y_species_genus = species_le_local.fit_transform(df_genus['Species'])

            scaler_species = StandardScaler().fit(X_genus)
            X_genus_scaled = scaler_species.transform(X_genus)

            species_clf = xgb.XGBClassifier(**XGB_PARAMS)
            species_clf.fit(X_genus_scaled, y_species_genus)

            species_classifiers[genus_name] = (species_clf, scaler_species, species_le_local)
        return species_classifiers

    def _predict_with_hierarchy(self, X, test_indices, predicted_genera, species_classifiers):
        """使用层次化结构进行预测。"""
        test_df = self.df.loc[test_indices].copy()
        test_df['predicted_genus'] = predicted_genera
        final_preds = np.zeros(len(test_df), dtype=int)

        for i, row_index in enumerate(tqdm(test_df.index, desc="层次化预测")):
            row = test_df.loc[row_index]
            pred_genus = row['predicted_genus']

            if pred_genus in species_classifiers:
                clf, scaler, species_le_local = species_classifiers[pred_genus]
                sample_features = X.columns
                sample_df = pd.DataFrame(row[sample_features].values.reshape(1, -1), columns=sample_features)
                sample_scaled = scaler.transform(sample_df)
                local_pred_label = clf.predict(sample_scaled)
                pred_species_name = species_le_local.inverse_transform(local_pred_label)
                final_preds[i] = self.species_le.transform(pred_species_name)[0]
            else:
                try:
                    the_only_species = self.df[self.df['Genus'] == pred_genus]['Species'].unique()[0]
                    final_preds[i] = self.species_le.transform([the_only_species])[0]
                except IndexError:
                    # Fallback: if something goes wrong, predict the most common class
                    most_common_class_label = self.species_le.transform([self.df['Species'].mode()[0]])[0]
                    final_preds[i] = most_common_class_label

        return final_preds

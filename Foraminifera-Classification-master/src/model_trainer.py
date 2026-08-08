# -*- coding: utf-8 -*-
"""
Standard (Flat) Model Trainer
描述: 这个模块负责训练和评估标准的（扁平化的）机器学习分类器。
      它包括数据预处理、模型训练、性能评估和结果可视化。
"""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, f1_score, confusion_matrix

# Models
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb

from src.config import RANDOM_STATE, TEST_SIZE, N_ESTIMATORS_RF, XGB_PARAMS, MODELING_DIR
from src.plotting import plot_confusion_matrix, plot_classification_report


class ModelTrainer:
    """训练、评估和比较不同的机器学习模型。"""

    def __init__(self, dataframe):
        self.df = dataframe
        self.X = None
        self.y = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.le = LabelEncoder()
        self.scaler = StandardScaler()
        self.results = {}
        self.best_model = None

    def preprocess_data(self):
        """为建模准备数据：划分数据集、编码标签和标准化特征。"""
        if self.df is None or self.df.empty:
            print("❌ DataFrame为空，无法预处理数据。")
            return False

        print("⚙️ 正在预处理数据用于建模...")
        feature_columns = self.df.columns.drop(['Image', 'Species', 'label', 'Genus'], errors='ignore')
        self.X = self.df[feature_columns]
        self.y = self.le.fit_transform(self.df['Species'])
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            self.X, self.y, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=self.y
        )
        self.X_train = self.scaler.fit_transform(self.X_train)
        self.X_test = self.scaler.transform(self.X_test)
        print("✅ 数据预处理完成。")
        return True

    def train_and_evaluate_models(self):
        """训练一系列模型并评估它们的性能。"""
        models = {
            "Logistic Regression": LogisticRegression(max_iter=1000, random_state=RANDOM_STATE),
            "Support Vector Machine": SVC(kernel='rbf', probability=True, random_state=RANDOM_STATE),
            "Random Forest": RandomForestClassifier(n_estimators=N_ESTIMATORS_RF, random_state=RANDOM_STATE, n_jobs=-1),
            "XGBoost": xgb.XGBClassifier(**XGB_PARAMS)
        }
        clean_class_names = [name.replace('_', ' ') for name in self.le.classes_]

        for name, model in models.items():
            print(f"--- 正在训练 {name} ---")
            model.fit(self.X_train, self.y_train)
            y_pred = model.predict(self.X_test)
            accuracy = accuracy_score(self.y_test, y_pred)
            f1 = f1_score(self.y_test, y_pred, average='weighted', zero_division=0)
            report_dict = classification_report(self.y_test, y_pred, target_names=clean_class_names, output_dict=True,
                                                zero_division=0)

            self.results[name] = {"model": model, "accuracy": accuracy, "f1_score": f1, "report": report_dict}
            print(f"✅ {name} - 准确率: {accuracy:.4f}, F1分数: {f1:.4f}")

            # 绘图
            cm = confusion_matrix(self.y_test, y_pred)
            plot_confusion_matrix(cm, name, clean_class_names)
            plot_classification_report(report_dict, name)

        self.summarize_results()

    def summarize_results(self):
        """总结所有模型的性能，并找出最佳模型。"""
        summary_df = pd.DataFrame({
            'Model': self.results.keys(),
            'Accuracy': [res['accuracy'] for res in self.results.values()],
            'F1 Score (Weighted)': [res['f1_score'] for res in self.results.values()]
        }).sort_values(by='F1 Score (Weighted)', ascending=False)

        print("\n--- 模型性能总结 ---")
        print(summary_df.to_string())

        summary_csv_path = f'{MODELING_DIR}/model_performance_summary.csv'
        summary_df.to_csv(summary_csv_path, index=False)
        print(f"✅ 性能总结已保存到 '{summary_csv_path}'")

        best_model_name = summary_df.iloc[0]['Model']
        self.best_model = self.results[best_model_name]['model']
        print(f"\n🏆 表现最佳的模型是: {best_model_name}")


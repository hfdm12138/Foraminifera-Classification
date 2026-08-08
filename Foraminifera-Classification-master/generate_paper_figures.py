# -*- coding: utf-8 -*-
"""
Generate Paper Figures
描述: 这个独立的脚本用于生成论文中使用的物种网格图。
      它从数据集中为每个物种挑选一个代表性图像，并将它们排列在一个网格中。
"""
import os
import matplotlib.pyplot as plt
from PIL import Image
import math

# --- 用户配置 ---
# 1. 数据集主文件夹的路径
#    默认指向项目结构中的 'data/Endless_Forams_training_set'
DATASET_PATH = r"data/Endless_Forams_training_set"

# 2. 输出文件夹路径
#    默认保存在 'results/paper_figures' 文件夹下
OUTPUT_DIR = r"results/paper_figures"
OUTPUT_FILENAME = "foram_species_grid.png"


def create_species_grid(dataset_path, output_path):
    """
    从数据集中生成物种示例图像的网格图。
    """
    try:
        species_folders = sorted([d for d in os.listdir(dataset_path) if os.path.isdir(os.path.join(dataset_path, d))])
        if not species_folders:
            print(f"错误: 在 '{dataset_path}' 中没有找到物种文件夹。请检查路径。")
            return

        num_species = len(species_folders)
        print(f"找到 {num_species} 个物种文件夹。")

        ncols = 7
        nrows = math.ceil(num_species / ncols)
        fig, axes = plt.subplots(nrows, ncols, figsize=(ncols * 2, nrows * 2.2))
        axes = axes.flatten()

        for i, folder_name in enumerate(species_folders):
            folder_path = os.path.join(dataset_path, folder_name)
            try:
                image_files = sorted(
                    [f for f in os.listdir(folder_path) if f.lower().endswith(('.png', '.jpg', '.jpeg'))])
                if not image_files:
                    axes[i].axis('off')
                    continue
                image_path = os.path.join(folder_path, image_files[0])
                img = Image.open(image_path)
                axes[i].imshow(img)
                axes[i].axis('off')

                parts = folder_name.replace('_', ' ').split()
                if len(parts) > 1:
                    genus_initial = parts[0][0] + '.'
                    species_name_formatted = fr"$\it{{{genus_initial} {parts[1]}}}$"
                else:
                    species_name_formatted = fr"$\it{{{parts[0]}}}$"
                axes[i].set_title(species_name_formatted, fontsize=10)

            except Exception as e:
                print(f"处理文件夹 '{folder_name}' 时出错: {e}")
                axes[i].axis('off')

        for i in range(num_species, len(axes)):
            axes[i].axis('off')

        plt.tight_layout(pad=0.8)

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"\n成功创建物种网格图: {output_path}")

    except FileNotFoundError:
        print(f"致命错误: 数据集路径 '{dataset_path}' 不存在。请检查 'DATASET_PATH' 变量。")
    except Exception as e:
        print(f"发生未知错误: {e}")


if __name__ == '__main__':
    # 设置全局绘图风格
    plt.style.use('seaborn-paper')
    plt.rcParams['font.family'] = 'Arial'

    output_image_path = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME)
    create_species_grid(DATASET_PATH, output_image_path)

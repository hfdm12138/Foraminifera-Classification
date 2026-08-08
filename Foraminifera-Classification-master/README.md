A Domain-Knowledge-Inspired Hierarchical Framework for Interpretable Morphological Classification of Complex Biological TaxaThis repository contains the official Python implementation for the paper "A Domain-Knowledge-Inspired Hierarchical Framework for Interpretable Morphological Classification of Complex Biological Taxa". The project demonstrates an interpretable, two-stage hierarchical classification framework that significantly improves the accuracy of classifying complex biological objects compared to standard "flat" machine learning models.<details><summary><strong>🌐 Language Translations / 其他语言翻译</strong></summary><details><summary>🇨🇳 <strong>中文 (Chinese)</strong></summary>领域知识驱动的可解释层次化框架，用于复杂生物类群的形态学分类本代码库是论文《领域知识驱动的可解释层次化框架，用于复杂生物类群的形态学分类》的官方Python实现。该项目展示了一个可解释的两阶段层次化分类框架，与标准的“扁平化”机器学习模型相比，它显著提高了复杂生物对象的分类准确性。摘要对于具有内在层次结构的复杂生物对象的分类，传统的“扁平化”机器学习模型面临着巨大挑战。本文提出了一种新颖的、可解释的、由领域知识驱动的层次化分类框架来解决此问题。我们使用一个大型公共图像数据集，对浮游有孔虫（一种具有复杂壳体形态的海洋原生生物）的形态种进行分类，从而验证了该框架的有效性。实验表明，标准的扁平化分类器性能平平（准确率仅为39.0%），而我们的层次化框架则极大地提升了性能，将分类准确率提高到68.0%（相对提升74%）。此外，通过利用可解释人工智能（XAI）技术，特别是SHAP，我们解构了模型的决策过程，以识别和量化驱动分类的关键形态学特征。这不仅增强了模型的透明度，也为领域专家提供了宝贵的、数据驱动的见解。项目特性自动化特征提取：从原始图像中提取11个主要形态学特征和3个工程特征。标准分类 vs. 层次化分类：实现并比较了标准（“扁平化”）分类器与我们新颖的两阶段层次化分类器。模型可解释性：使用SHAP（SHapley Additive exPlanations）和特征重要性分析来解释模型决策。可复现性：从数据处理到最终结果的整个流程，都可以通过一个命令运行。断点续跑：流程支持从上一个完成的阶段恢复，在重复运行时能显著节省时间。项目结构Foraminifera-Classification/
├── data/
│   └── (请将 'Endless_Forams_training_set' 数据集放在这里)
├── results/
├── src/
├── main.py
├── generate_paper_figures.py
├── requirements.txt
└── README.md
安装与设置1. 克隆代码库git clone [https://github.com/your-username/Foraminifera-Classification.git](https://github.com/your-username/Foraminifera-Classification.git)
cd Foraminifera-Classification
2. 安装依赖建议使用虚拟环境。# 创建并激活虚拟环境
python -m venv venv
source venv/bin/activate  # Windows系统请使用 `venv\Scripts\activate`

# 安装所需包
pip install -r requirements.txt
3. 下载并放置数据集从源地址下载 "Endless Forams" 数据集：Hsiang et al., 2016 (NSF Award)。解压数据集。在项目根目录创建一个 data/ 文件夹。将解压后的 Endless_Forams_training_set 文件夹移动到 data/ 目录中。如何使用运行完整流程要运行完整的分析流程（特征提取、模型训练、评估和解释），请执行主脚本：python main.py
生成论文图表要生成论文中使用的物种网格图，请运行：python generate_paper_figures.py
引用本研究工作目前正在审稿中。如果您的研究中使用了本代码或方法，我们建议引用我们投稿的论文。论文一经发表，我们将立即更新下方的BibTeX条目。@misc{yourlastname2025hierarchical,
  title={A Domain-Knowledge-Inspired Hierarchical Framework for Interpretable Morphological Classification of Complex Biological Taxa},
  author={Your Name and Co-author Name},
  year={2025},
  note={Under review}
}
版权说明© 2025, [你的名字]. 保留所有权利。</details><details><summary>🇯🇵 <strong>日本語 (Japanese)</strong></summary>複雑な生物学的分類群の解釈可能な形態学的分類のための、ドメイン知識に触発された階層的フレームワークこのリポジトリは、論文「複雑な生物学的分類群の解釈可能な形態学的分類のための、ドメイン知識に触発された階層的フレームワーク」の公式Python実装です。概要固有の階層構造を持つ複雑な生物学的オブジェクトの分類は、従来の「フラット」な機械学習モデルにとって大きな課題です。本稿では、この問題に対処するために設計された、ドメイン知識に触発された新しい解釈可能な階層的分類フレームワークを紹介します。特徴自動化された特徴抽出標準分類 vs. 階層的分類モデルの解釈可能性再現性チェックポイント機能プロジェクト構造Foraminifera-Classification/
├── data/
├── results/
├── src/
├── main.py
├── generate_paper_figures.py
├── requirements.txt
└── README.md
セットアップ1. リポジトリのクローンgit clone [https://github.com/your-username/Foraminifera-Classification.git](https://github.com/your-username/Foraminifera-Classification.git)
cd Foraminifera-Classification
2. 依存関係のインストールpip install -r requirements.txt
3. データセットのダウンロードと配置「Endless Forams」データセットをソースからダウンロードします：Hsiang et al., 2016 (NSF Award)。data/ ディレクトリに配置します。使用方法完全なパイプラインの実行python main.py
論文用図の生成python generate_paper_figures.py
引用この研究は現在査読中です。このコードや方法論を研究で使用する場合は、投稿中の論文を引用することをお勧めします。論文が受理され次第、以下のBibTeXエントリを更新します。@misc{yourlastname2025hierarchical,
  title={A Domain-Knowledge-Inspired Hierarchical Framework for Interpretable Morphological Classification of Complex Biological Taxa},
  author={Your Name and Co-author Name},
  year={2025},
  note={Under review}
}
著作権© 2025, [あなたの名前]. All rights reserved.</details><details><summary>🇫🇷 <strong>Français (French)</strong></summary>Un Cadre Hiérarchique Inspiré par la Connaissance du Domaine pour la Classification Morphologique Interprétable de Taxons Biologiques ComplexesCe dépôt contient l'implémentation Python officielle de l'article "Un Cadre Hiérarchique Inspiré par la Connaissance du Domaine pour la Classification Morphologique Interprétable de Taxons Biologiques Complexes".RésuméLa classification d'objets biologiques complexes avec des structures hiérarchiques inhérentes pose un défi important. Cet article présente un nouveau cadre de classification hiérarchique, interprétable et inspiré par la connaissance du domaine.FonctionnalitésExtraction Automatisée de CaractéristiquesClassification Standard vs. HiérarchiqueInterprétation du ModèleReproductibilitéPoints de ContrôleStructure du ProjetForaminifera-Classification/
├── data/
├── results/
├── src/
├── main.py
├── generate_paper_figures.py
├── requirements.txt
└── README.md
Installation1. Cloner le Dépôtgit clone [https://github.com/your-username/Foraminifera-Classification.git](https://github.com/your-username/Foraminifera-Classification.git)
cd Foraminifera-Classification
2. Installer les Dépendancespip install -r requirements.txt
3. Télécharger l'Ensemble de DonnéesTéléchargez l'ensemble de données "Endless Forams" depuis sa source : Hsiang et al., 2016 (NSF Award).Placez-le dans le répertoire data/.UtilisationExécuter le Pipeline Completpython main.py
Générer les Figures de l'Articlepython generate_paper_figures.py
CitationCe travail est actuellement en cours d'évaluation. Si vous utilisez ce code ou cette méthodologie dans vos recherches, nous vous suggérons de faire référence à notre manuscrit soumis. L'entrée BibTeX sera mise à jour dès la publication.@misc{yourlastname2025hierarchical,
  title={A Domain-Knowledge-Inspired Hierarchical Framework for Interpretable Morphological Classification of Complex Biological Taxa},
  author={Your Name and Co-author Name},
  year={2025},
  note={Under review}
}
Droits d'auteur© 2025, [Votre Nom]. Tous droits réservés.</details><details><summary>🇷🇺 <strong>Русский (Russian)</strong></summary>Иерархическая структура на основе знаний в предметной области для интерпретируемой морфологической классификации сложных биологических таксоновЭтот репозиторий содержит официальную реализацию на Python для статьи "Иерархическая структура на основе знаний в предметной области для интерпретируемой морфологической классификации сложных биологических таксонов".АннотацияКлассификация сложных биологических объектов с присущей им иерархической структурой представляет собой серьезную проблему. В данной статье представлена новая, интерпретируемая и основанная на знаниях в предметной области иерархическая классификационная структура.ОсобенностиАвтоматизированное извлечение признаковСтандартная и иерархическая классификацияИнтерпретация моделиВоспроизводимостьКонтрольные точкиСтруктура проектаForaminifera-Classification/
├── data/
├── results/
├── src/
├── main.py
├── generate_paper_figures.py
├── requirements.txt
└── README.md
Установка1. Клонировать репозиторийgit clone [https://github.com/your-username/Foraminifera-Classification.git](https://github.com/your-username/Foraminifera-Classification.git)
cd Foraminifera-Classification
2. Установить зависимостиpip install -r requirements.txt
3. Скачать набор данныхСкачайте набор данных "Endless Forams" из его источника: Hsiang et al., 2016 (NSF Award).Поместите его в каталог data/.ИспользованиеЗапуск полного конвейераpython main.py
Создание иллюстраций для статьиpython generate_paper_figures.py
ЦитированиеЭта работа в настоящее время находится на рецензировании. Если вы используете этот код или методологию в своих исследованиях, мы рекомендуем ссылаться на нашу представленную рукопись. Запись BibTeX будет обновлена после публикации.@misc{yourlastname2025hierarchical,
  title={A Domain-Knowledge-Inspired Hierarchical Framework for Interpretable Morphological Classification of Complex Biological Taxa},
  author={Your Name and Co-author Name},
  year={2025},
  note={Under review}
}
Авторское право© 2025, [Ваше Имя]. Все права защищены.</details><details><summary>🇰🇷 <strong>한국어 (Korean)</strong></summary>복잡한 생물학적 분류군의 해석 가능한 형태학적 분류를 위한 도메인 지식 기반 계층적 프레임워크이 저장소는 "복잡한 생물학적 분류군의 해석 가능한 형태학적 분류를 위한 도메인 지식 기반 계층적 프레임워크" 논문의 공식 파이썬 구현입니다.초록내재된 계층 구조를 가진 복잡한 생물학적 객체의 분류는 기존의 "플랫" 머신러닝 모델에 상당한 도전 과제를 제기합니다. 본 논문은 이 문제를 해결하기 위해 설계된, 도메인 지식에 기반한 새롭고 해석 가능한 계층적 분류 프레임워크를 소개합니다.특징자동화된 특징 추출표준 분류 대 계층적 분류모델 해석 가능성재현성체크포인팅프로젝트 구조Foraminifera-Classification/
├── data/
├── results/
├── src/
├── main.py
├── generate_paper_figures.py
├── requirements.txt
└── README.md
설정1. 저장소 복제git clone [https://github.com/your-username/Foraminifera-Classification.git](https://github.com/your-username/Foraminifera-Classification.git)
cd Foraminifera-Classification
2. 의존성 설치pip install -r requirements.txt
3. 데이터셋 다운로드 및 배치소스에서 "Endless Forams" 데이터셋을 다운로드합니다: Hsiang et al., 2016 (NSF Award).data/ 디렉토리에 배치합니다.사용법전체 파이프라인 실행python main.py
논문 그림 생성python generate_paper_figures.py
인용이 연구는 현재 심사 중입니다. 연구에 이 코드나 방법론을 사용하는 경우, 제출된 원고를 참조하는 것을 권장합니다. 논문이 출판되면 BibTeX 항목이 업데이트될 것입니다.@misc{yourlastname2025hierarchical,
  title={A Domain-Knowledge-Inspired Hierarchical Framework for Interpretable Morphological Classification of Complex Biological Taxa},
  author={Your Name and Co-author Name},
  year={2025},
  note={Under review}
}
저작권© 2025, [당신의 이름]. 모든 권리 보유.</details><details><summary>🇩🇪 <strong>Deutsch (German)</strong></summary>Ein domänenwissens-inspiriertes hierarchisches Framework zur interpretierbaren morphologischen Klassifikation komplexer biologischer TaxaDieses Repository enthält die offizielle Python-Implementierung für das Paper "Ein domänenwissens-inspiriertes hierarchisches Framework zur interpretierbaren morphologischen Klassifikation komplexer biologischer Taxa".ZusammenfassungDie Klassifikation komplexer biologischer Objekte mit inhärenten hierarchischen Strukturen stellt eine erhebliche Herausforderung dar. Dieses Paper stellt ein neuartiges, interpretierbares und vom Domänenwissen inspiriertes hierarchisches Klassifikationsframework vor.MerkmaleAutomatisierte MerkmalsextraktionStandard- vs. hierarchische KlassifikationModellinterpretationReproduzierbarkeitCheckpointingProjektstrukturForaminifera-Classification/
├── data/
├── results/
├── src/
├── main.py
├── generate_paper_figures.py
├── requirements.txt
└── README.md
Einrichtung1. Klonen des Repositorysgit clone [https://github.com/your-username/Foraminifera-Classification.git](https://github.com/your-username/Foraminifera-Classification.git)
cd Foraminifera-Classification
2. Installation der Abhängigkeitenpip install -r requirements.txt
3. Herunterladen des DatensatzesLaden Sie den "Endless Forams"-Datensatz von seiner Quelle herunter: Hsiang et al., 2016 (NSF Award).Platzieren Sie ihn im data/-Verzeichnis.VerwendungAusführen der vollständigen Pipelinepython main.py
Erstellen der Abbildungen für das Paperpython generate_paper_figures.py
ZitatDiese Arbeit wird derzeit begutachtet. Wenn Sie diesen Code oder diese Methodik in Ihrer Forschung verwenden, empfehlen wir, auf unser eingereichtes Manuskript zu verweisen. Der BibTeX-Eintrag wird nach der Veröffentlichung aktualisiert.@misc{yourlastname2025hierarchical,
  title={A Domain-Knowledge-Inspired Hierarchical Framework for Interpretable Morphological Classification of Complex Biological Taxa},
  author={Your Name and Co-author Name},
  year={2025},
  note={Under review}
}
Urheberrecht© 2025, [Ihr Name]. Alle Rechte vorbehalten.</details></details>AbstractThe classification of complex biological objects with inherent hierarchical structures poses a significant challenge for conventional "flat" machine learning models. This paper introduces a novel, interpretable, and domain-knowledge-inspired hierarchical classification framework designed to address this issue. We validate this framework on the morphospecies classification of planktic foraminifera using a large public image dataset. Our experiments demonstrate that while standard flat classifiers achieve modest performance (39.0% accuracy), our hierarchical framework dramatically improves it to 68.0% (a 74% relative improvement). Furthermore, by leveraging explainable AI (XAI) techniques, specifically SHAP, we deconstruct the model's decisions to identify the key morphological features driving the classification. This not only enhances model transparency but also provides valuable, data-driven insights for domain experts.FeaturesAutomated Feature Extraction: Extracts 11 primary and 3 engineered morphological features from raw images.Standard vs. Hierarchical Classification: Implements and compares both standard ("flat") classifiers and our novel two-stage hierarchical classifier.Model Interpretation: Uses SHAP (SHapley Additive exPlanations) and feature importance analysis to explain model decisions.Reproducibility: The entire pipeline, from data processing to final results, can be run with a single command.Checkpointing: The pipeline supports resuming from the last completed stage, saving significant time during reruns.Project StructureThe repository is organized as follows:Foraminifera-Classification/
├── data/
│   └── (Place the 'Endless_Forams_training_set' dataset here)
├── results/
├── src/
├── main.py
├── generate_paper_figures.py
├── requirements.txt
└── README.md
Setup1. Clone the Repositorygit clone [https://github.com/your-username/Foraminifera-Classification.git](https://github.com/your-username/Foraminifera-Classification.git)
cd Foraminifera-Classification
2. Install DependenciesIt is recommended to use a virtual environment.# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`

# Install the required packages
pip install -r requirements.txt
3. Download and Place the DatasetDownload the "Endless Forams" dataset from its source: Hsiang et al., 2016 (NSF Award).Unzip the dataset.Create a data/ directory in the project root.Move the unzipped Endless_Forams_training_set folder into the data/ directory.UsageRunning the Full PipelineTo run the entire analysis pipeline (feature extraction, model training, evaluation, and interpretation), execute the main script:python main.py
Generating Paper FiguresTo generate the species grid figure used in the paper, run:python generate_paper_figures.py
CitationThis work is currently under review. If you use this code or methodology in your research, we recommend citing our submitted manuscript. The BibTeX entry will be updated upon publication.@misc{yourlastname2025hierarchical,
  title={A Domain-Knowledge-Inspired Hierarchical Framework for Interpretable Morphological Classification of Complex Biological Taxa},
  author={Your Name and Co-author Name},
  year={2025},
  note={Under review}
}
Copyright© 2025, [Your Name]. All Rights Reserved.
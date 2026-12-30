# Generated from: yy.ipynb
# Converted at: 2026-12-30T18:45:08.794Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

# Python Programming for Data Science: Practical File

A collection of hands-on practicals that take Python from the basics through data cleaning, analysis, visualization and a first machine learning model.

- **Course:** Programming for Data Science
- **Submitted by:** c7752467
- **Institution:** College or university name
- **Academic year:** 2026/2027

## Aim

To introduce the fundamental principles of programming using Python, with a focus on data structures, algorithms, object-oriented programming and data mining techniques. It develops practical coding skills essential for data manipulation, analysis and implementation of data science and data mining workflows.

## List of practicals

| Week | Title | What it covers | Notebook |
|-----|-------|----------------|----------|
| Week 1 | Programming for Data Science: Code Quality, Debugging and Development Environment | Introduction to PDS; code formatting; imports; code completion; debugging; scripting and console use. Level 7 emphasis: readable code, error diagnosis and development hygiene. | [Week 1](https://github.com/Tobi1501-bit/PDS_MAIDS2026_Tobiloba_C7752467/tree/dff1c5e3968ec89b39234ab13d2422111322941d/Week%201) |
| Week 2 | NumPy Data Structures: Arrays, Indexing, Sorting and Efficient Computation | Arrays, indexing, slicing, sorting and masking. Level 7 emphasis: selecting efficient/vectorised approaches and explaining implementation choices | [Week 2](https://github.com/Tobi1501-bit/PDS_MAIDS2026_Tobiloba_C7752467/tree/dff1c5e3968ec89b39234ab13d2422111322941d/Week2) |
| Week 3 | Pandas Data Manipulation: DataFrames, Querying, Indexing and Resampling | DataFrames, selection, slicing, indexing, querying and resampling. Level 7 emphasis: data quality, efficient manipulation and reproducible workflows | [Week 3](https://github.com/Tobi1501-bit/PDS_MAIDS2026_Tobiloba_C7752467/tree/5bb6aae5e986c673a463e5752bf9dd5fd50272e6/Week%203) |
| Week 4 | Exploratory Data Analysis: Statistical Summaries, Distributions and Relationships | Central tendency, descriptive statistics and EDA. Extend existing activities to distributions, correlation, visualisation and interpretation of patterns. | [Week 4](https://github.com/Tobi1501-bit/PDS_MAIDS2026_Tobiloba_C7752467/tree/5bb6aae5e986c673a463e5752bf9dd5fd50272e6/Week%204) |
| Week 6 | Data Acquisition and File Handling: CSV/JSON, Validation and Workflow Automation | Loading and writing data using pandas and related tools. Add validation, structured file handling and simple automation of repetitive data-processing tasks. | [Week 6](https://github.com/Tobi1501-bit/PDS_MAIDS2026_Tobiloba_C7752467/tree/5bb6aae5e986c673a463e5752bf9dd5fd50272e6/Week%206) |
| Week 7 | Modular Programming and Object-Oriented Design: Functions, Classes and Reuse| Functions, parameters, scope, classes, objects and constructors. Level 7 emphasis: encapsulation, modularity, reuse and software hygiene. | [Week 7](https://github.com/Tobi1501-bit/PDS_MAIDS2026_Tobiloba_C7752467/tree/5bb6aae5e986c673a463e5752bf9dd5fd50272e6/Week%207) |
| Week 8 | Data Mining Foundations: Feature Preparation, Pattern Discovery and Introductory Algorithms | Retain the existing introductory ML activities while reframing them within data mining. Introduce feature preparation and an appropriate introductory technique such as clustering; consider pattern discovery/anomaly detection where appropriate. | [Week 8](https://github.com/Tobi1501-bit/PDS_MAIDS2026_Tobiloba_C7752467/tree/5bb6aae5e986c673a463e5752bf9dd5fd50272e6/Week%208) |
| Week 9 | Reproducible Python Solutions: Testing, Packaging, Environments and Serialization | Model serialization and packaging. Extend with unit-testing concepts, error handling, reproducible environments, notebooks versus scripts, logging and version-control awareness. | [Week 9](https://github.com/Tobi1501-bit/PDS_MAIDS2026_Tobiloba_C7752467/tree/5bb6aae5e986c673a463e5752bf9dd5fd50272e6/Week%209) |
| Week 10 | From Data Workflow to Application: GUI, Deployment and Reusable Automation | Existing GUI/model deployment activity retained. Emphasise modular application structure, reusable components and automation of an end-to-end data workflow. | [Week 10](https://github.com/Tobi1501-bit/PDS_MAIDS2026_Tobiloba_C7752467/tree/5bb6aae5e986c673a463e5752bf9dd5fd50272e6/Week%2010) |


## Tech stack

- **Language:** Python
- **Libraries:** NumPy, Pandas, Matplotlib, Seaborn, scikit-learn
- **Environment:** Pycharm

## Project structure

```
Programming-for-data-science-practicals/
├── practicals/        # one notebook per practical
│   ├── Week_1_Programming_for_Data_Science
│   │   ├── Practical_1.py
│   │   ├── Practical_2.py
│   ├── Week_2_NumPy_Data_Structures
│   │   ├── Practical_1.py
│   │   ├── Practical_2.py
│   └── ...
├── datasets/          # CSV files used in the practicals
├── outputs/           # screenshots and saved plots
└── README.md
```

## Getting started

```bash
git clone <repo-url>
cd python-data-science-practicals

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install numpy pandas matplotlib seaborn scikit-learn jupyter
jupyter notebook
```

Open any file in `practicals/` and choose **Run All**. The notebooks read their data from the `datasets/` folder, so keep the structure shown above. You can also upload a notebook to Google Colab and run it there with no installation.

## Datasets

Note the source of each dataset you use, for example:

- `iris.csv`: Iris flower measurements (UCI Machine Learning Repository)
- `titanic.csv`: passenger records (Kaggle)

## Sample output

![Scatter plot from Practical 7](outputs/practical_07_scatter.png)

## Learning outcomes

- Write clear Python programs using functions and built-in data structures
- Load, clean and transform data with NumPy and Pandas
- Create visualizations that communicate findings
- Summarize a dataset with descriptive statistics and exploratory analysis
- Build and evaluate a simple machine learning model

## References

- Python documentation: https://docs.python.org/3/
- NumPy documentation: https://numpy.org/doc/
- pandas documentation: https://pandas.pydata.org/docs/
- Matplotlib documentation: https://matplotlib.org/stable/
- scikit-learn documentation: https://scikit-learn.org/stable/
- Course textbook / lab manual

## License

For academic use.

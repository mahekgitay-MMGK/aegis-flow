"""Requirements for a data analysis agent.

A data analysis agent needs a clearly defined goal and access to relevant,
authorized data. It should inspect and validate the data, handle missing or
inconsistent values appropriately, and choose methods that fit the question.
It may use approved tools to calculate statistics, create charts, or run models,
while keeping a record of its steps and assumptions.

Results should be accurate, reproducible, and explained in plain language,
including limitations and uncertainty. The agent must protect sensitive data,
respect access controls, and request human review before consequential actions
or when the data or conclusions are unclear.

"""

# Common Python packages for data analysis.
PYTHON_REQUIREMENTS = [
	"numpy",
	"pandas",
	"scipy",
	"matplotlib",
	"seaborn",
	"scikit-learn",
	"jupyter",
]

# NumPy theory and example:
# NumPy is a Python library for working with numerical data. Its ndarray type
# stores values in arrays and supports vectorized operations, applying a
# calculation to every element without writing an explicit loop. Arrays also
# support useful operations such as calculating a mean.
#
# Example:
# import numpy as np
# values = np.array([1, 2, 3])
# doubled = values * 2  # array([2, 4, 6])
# average = values.mean()  # 2.0

# Pandas theory and example:
# Pandas is a Python library for organizing and analyzing tabular data. Its
# DataFrame stores labeled rows and columns, making it easy to select, filter,
# and summarize data. A Series represents a single labeled column.
#
# Example:
# import pandas as pd
# data = pd.DataFrame({"name": ["Ada", "Linus"], "score": [95, 88]})
# high_scores = data[data["score"] >= 90]
# average_score = data["score"].mean()  # 91.5

# SciPy theory and example:
# SciPy extends scientific computing in Python with tools for optimization,
# integration, linear algebra, and statistical analysis. It is commonly used
# for numerical methods and hypothesis testing in data analysis.
#
# Example:
# from scipy import stats
# group_a = [78, 82, 85, 91, 88]
# group_b = [72, 76, 79, 83, 80]
# result = stats.ttest_ind(group_a, group_b)
# print(result.statistic)
# print(result.pvalue)
'''
matplotlib theory and example:
# Matplotlib is a Python library for creating static, animated, and interactive
# visualizations. It provides a flexible interface for generating plots, charts,
# and figures, allowing customization of colors, labels, and styles.        
# Example:
# import matplotlib.pyplot as plt
# x = [1, 2, 3, 4]
#   
# y = [10, 20, 25, 30]
# plt.plot(x, y)
# plt.title("Sample Line Plot")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()
#'''
'''
seaborn theory and example:
# Seaborn is a Python data visualization library based on Matplotlib. It provides
# a high-level interface for creating attractive and informative statistical
# graphics. Seaborn simplifies the process of creating complex visualizations
# by providing built-in themes, color palettes, and functions for visualizing
# distributions, relationships, and categorical data.
# Example:
# import seaborn as sns
# import matplotlib.pyplot as plt
# tips = sns.load_dataset("tips")
# sns.scatterplot(x="total_bill", y="tip", data=tips, hue="time")
# plt.title("Scatter Plot of Total Bill vs Tip")
# plt.xlabel("Total Bill")
# plt.ylabel("Tip")
# plt.show()

'''
"scikit-learn theory and example:"
"# Scikit-learn is a Python library for machine learning and data mining. It"
" provides simple and efficient tools for data preprocessing, model selection, and evaluation. Scikit-learn supports various supervised and unsupervised learning algorithms, including regression, classification, clustering, and dimensionality reduction."
"# Example:"
"import numpy as np"
"from sklearn.model_selection import train_test_split"
"from sklearn.linear_model import LinearRegression"
"# Generate sample data"
"X = np.array([[1], [2], [3], [4], [5]])"
"y = np.array([2, 4, 5, 4, 5])"
"# Split data into training and testing sets"
"   "
"X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)"
"# Create and train a linear regression model"
"model = LinearRegression()"
"model.fit(X_train, y_train)"
"# Make predictions on the test set"
"y_pred = model.predict(X_test)"

'''
jupyter theory and example:
# Jupyter is an open-source web application that allows you to create and share
# documents containing live code, equations, visualizations, and narrative text.
# It supports multiple programming languages, including Python, and is widely
# used for data analysis, scientific research, and machine learning. Jupyter
# notebooks provide an interactive environment for exploring data, running code,
# and documenting findings in a single document.
# Example:
# To start a Jupyter notebook, run the following command in your terminal:
# jupyter notebook

'''
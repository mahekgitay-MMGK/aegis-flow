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

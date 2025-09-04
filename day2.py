# Day 2: Working with Data & Visualization
# Training Curriculum - Introduction to Python & AI/ML with Python
# Using Marimo Notebooks

import marimo

__generated_with = "0.15.0"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def intro_data(mo):
    mo.md(
        r"""
    ## 2.1 Working with Data
    We'll learn how to:
    - Read and write files (CSV, JSON, Excel basics)
    - Use NumPy for numerical operations
    - Use Pandas for tabular datasets
    - Do basic data cleaning
    """
    )
    return


@app.cell
def file_handling():
    import pandas as pd

    # Example CSV data (simulate small crop dataset)
    crop_data_dict = {
        "Year": [2020, 2021, 2022, 2023],
        "Yield": [3.5, 4.0, 4.2, None],  # Notice the missing value
        "Rainfall": [1200, 1350, 1100, 1400],
    }
    crop_data_df = pd.DataFrame(crop_data_dict)
    crop_data_df.to_csv("crop_data.csv", index=False)

    # Load back CSV
    crop_data_loaded = pd.read_csv("crop_data.csv")

    crop_data_loaded
    return (crop_data_loaded,)


@app.cell
def clean_missing(crop_data_loaded):
    # Fill missing values with mean
    crop_data_cleaned = crop_data_loaded.fillna(crop_data_loaded["Yield"].mean())

    crop_data_cleaned
    return (crop_data_cleaned,)


@app.cell
def numpy_example():
    import numpy as np

    num_array = np.array([1, 2, 3, 4, 5])
    num_mean = np.mean(num_array)
    num_std = np.std(num_array)

    print(f'Array: {num_array}')
    print(f'Mean: {num_mean}')
    print(f'Standard Deviation: {num_std}')
    return


@app.cell
def pandas_summary(crop_data_cleaned):
    avg_yield_value = crop_data_cleaned["Yield"].mean()
    avg_rainfall_value = crop_data_cleaned["Rainfall"].mean()

    print(f'Average Yield Value: {avg_yield_value}')
    print(f'Average Rainfall Value: {avg_rainfall_value}')
    return


@app.cell(hide_code=True)
def intro_visuals(mo):
    mo.md(
        r"""
    ## 2.1 Visualization Basics
    We'll use:
    - **Matplotlib** for plots, bar charts, histograms
    - **Seaborn** for correlations and distributions
    """
    )
    return


@app.cell
def matplotlib_example(crop_data_cleaned):
    def _():
        import matplotlib.pyplot as plt

        plt.plot(crop_data_cleaned["Year"], crop_data_cleaned["Yield"], marker="o")
        plt.title("Crop Yield Over Years")
        plt.xlabel("Year")
        plt.ylabel("Yield (tons/hectare)")
        return plt.show()


    _()
    return


@app.cell
def seaborn_example(crop_data_cleaned):
    import seaborn as sns
    import matplotlib.pyplot as plt

    sns.scatterplot(x="Rainfall", y="Yield", data=crop_data_cleaned)
    plt.title("Rainfall vs Yield")
    plt.show()
    return


@app.cell(hide_code=True)
def exercise_section(mo):
    mo.md(
        r"""
    ### Exercise
    1. Load your own CSV dataset (or modify `crop_data.csv`).
    2. Clean missing values.
    3. Find the average of a numeric column.
    4. Make at least **two plots** (line chart + scatter plot).

    **Tip:** Use the Pandas docs if stuck 👉 [https://pandas.pydata.org/docs/](https://pandas.pydata.org/docs/)
    """
    )
    return


@app.cell(hide_code=True)
def references_section(mo):
    mo.md(
        r"""
    ## References & Resources
    - Pandas Documentation → [https://pandas.pydata.org/docs/](https://pandas.pydata.org/docs/)
    - NumPy Quickstart → [https://numpy.org/doc/stable/user/quickstart.html](https://numpy.org/doc/stable/user/quickstart.html)
    - Matplotlib Tutorials → [https://matplotlib.org/stable/tutorials/index.html](https://matplotlib.org/stable/tutorials/index.html)
    - Seaborn User Guide → [https://seaborn.pydata.org/tutorial.html](https://seaborn.pydata.org/tutorial.html)
    """
    )
    return


if __name__ == "__main__":
    app.run()

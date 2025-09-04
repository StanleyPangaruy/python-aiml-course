import marimo

__generated_with = "0.9.1"
app = marimo.App()

@app.cell
def __():
    import marimo as mo
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    return mo, pd, np, plt, sns

@app.cell
def __(mo):
    mo.md("# Day 2: Working with Data and Visualization")
    return

@app.cell
def __(mo):
    mo.md("## 1.3 Working with Data")
    return

@app.cell
def __(mo):
    mo.md("### File Handling: Reading a CSV File")
    return

@app.cell
def __(mo, pd):
    # Sample crop dataset (simulating a CSV file)
    crop_data = """Year,Crop,Yield,Rainfall
2018,Wheat,3.5,450
2019,Wheat,3.8,500
2020,Wheat,3.2,400
2021,Wheat,4.0,550
2022,Wheat,3.7,480
"""
    # Save to a temporary CSV file
    with open("crop_data.csv", "w") as f:
        f.write(crop_data)
    
    # Read the CSV file using Pandas
    df = pd.read_csv("crop_data.csv")
    mo.md(f"**Loaded Crop Dataset:**\n\n{df.to_markdown(index=False)}")
    return df, crop_data

@app.cell
def __(mo):
    mo.md("### NumPy Arrays for Math & Stats")
    return

@app.cell
def __(df, np, mo):
    # Convert Yield column to NumPy array
    yields = df['Yield'].to_numpy()
    
    # Basic statistics with NumPy
    mean_yield = np.mean(yields)
    std_yield = np.std(yields)
    max_yield = np.max(yields)
    
    mo.md(f"""
**NumPy Calculations:**
- Mean Yield: {mean_yield:.2f} tons
- Standard Deviation: {std_yield:.2f} tons
- Maximum Yield: {max_yield:.2f} tons
    """)
    return max_yield, mean_yield, std_yield, yields

@app.cell
def __(mo):
    mo.md("### Pandas Dataframes for Data Analysis")
    return

@app.cell
def __(df, mo):
    # Check for missing values
    missing_values = df.isnull().sum()
    
    mo.md(f"""
**Missing Values Check:**
\n\n{missing_values.to_markdown()}
\n\nNo missing values in our dataset, but in real-world data, we often need to handle them.
    """)
    
    # Simulate missing value and handle it
    df_with_missing = df.copy()
    df_with_missing.loc[2, 'Rainfall'] = None
    
    mo.md("**Simulated Missing Data:**\n\n" + df_with_missing.to_markdown(index=False))
    
    # Fill missing values with mean
    df_with_missing['Rainfall'] = df_with_missing['Rainfall'].fillna(df_with_missing['Rainfall'].mean())
    
    mo.md("**After Filling Missing Rainfall with Mean:**\n\n" + df_with_missing.to_markdown(index=False))
    return df_with_missing, missing_values

@app.cell
def __(mo):
    mo.md("### Exercise: Analyze Crop Dataset")
    return

@app.cell
def __(df, mo, np):
    # Compute average yield
    avg_yield = df['Yield'].mean()
    
    # Compute yearly trend (difference in yield year-over-year)
    df['Yield_Change'] = df['Yield'].diff()
    
    mo.md(f"""
**Exercise Results:**
- Average Yield: {avg_yield:.2f} tons
\n\n**Yearly Trend (Yield Change):**\n\n{df[['Year', 'Yield', 'Yield_Change']].to_markdown(index=False)}
    """)
    return avg_yield

@app.cell
def __(mo):
    mo.md("## 1.4 Visualization Basics")
    return

@app.cell
def __(mo):
    mo.md("### Matplotlib: Line Plot of Yield Over Years")
    return

@app.cell
def __(df, plt, mo):
    plt.figure(figsize=(8, 5))
    plt.plot(df['Year'], df['Yield'], marker='o', color='blue')
    plt.title('Crop Yield Over Years')
    plt.xlabel('Year')
    plt.ylabel('Yield (tons)')
    plt.grid(True)
    mo.pyplot(plt)
    return

@app.cell
def __(mo):
    mo.md("### Seaborn: Scatter Plot of Rainfall vs Yield")
    return

@app.cell
def __(df, sns, plt, mo):
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x='Rainfall', y='Yield', hue='Year', size='Yield', sizes=(50, 200))
    plt.title('Rainfall vs Crop Yield')
    plt.xlabel('Rainfall (mm)')
    plt.ylabel('Yield (tons)')
    mo.pyplot(plt)
    return

@app.cell
def __(mo):
    mo.md("### Matplotlib: Histogram of Rainfall")
    return

@app.cell
def __(df, plt, mo):
    plt.figure(figsize=(8, 5))
    plt.hist(df['Rainfall'], bins=5, color='green', edgecolor='black')
    plt.title('Rainfall Distribution')
    plt.xlabel('Rainfall (mm)')
    plt.ylabel('Frequency')
    mo.pyplot(plt)
    return

@app.cell
def __(mo):
    mo.md("### Seaborn: Correlation Heatmap")
    return

@app.cell
def __(df, sns, plt, mo):
    plt.figure(figsize=(6, 4))
    correlation_matrix = df[['Yield', 'Rainfall']].corr()
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm')
    plt.title('Correlation Heatmap')
    mo.pyplot(plt)
    return correlation_matrix

@app.cell
def __(mo):
    mo.md("""
### Exercise: Visualize Rainfall vs Yield
- The scatter plot above shows the relationship between rainfall and yield.
- Try modifying the plot (e.g., change colors, add a regression line with `sns.regplot`).
    """)
    return

@app.cell
def __(df, sns, plt, mo):
    plt.figure(figsize=(8, 5))
    sns.regplot(data=df, x='Rainfall', y='Yield', color='purple')
    plt.title('Rainfall vs Yield with Regression Line')
    plt.xlabel('Rainfall (mm)')
    plt.ylabel('Yield (tons)')
    mo.pyplot(plt)
    return

if __name__ == "__main__":
    app.run()
# Day 3: Preparing for AI/ML
# Training Curriculum - Introduction to Python & AI/ML with Python
# Using Marimo Notebooks

import marimo

__generated_with = "0.15.0"
app = marimo.App()


@app.cell(hide_code=True)
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def lesson_images(mo):
    mo.md(
        r"""
    ## 3.1 Images as Data (Concepts & Lessons)

    In Python, images are just **arrays of pixels**:
    - A grayscale image is a 2D array (height × width).
    - A color image (RGB) is a 3D array (height × width × 3 channels).

    ### Common Libraries
    - **Pillow (PIL)** → Easy for opening, resizing, and saving images.
    - **NumPy** → Turns an image into a numerical array for processing.
    - **scikit-image** → Higher-level image processing.
    - (Optional: OpenCV, but heavy to install.)

    ### Example Workflow (with Pillow)
    ```python
    from PIL import Image
    import numpy as np

    # Load image
    img = Image.open("plant.jpg")

    # Convert to grayscale
    gray = img.convert("L")

    # Resize
    resized = img.resize((100, 100))

    # Convert to array
    arr = np.array(gray)
    print(arr.shape)   # (100, 100)
    ```

    ### Basic Image Operations
    - **Resizing** → `img.resize((width, height))`
    - **Grayscale conversion** → `img.convert("L")`
    - **Cropping** → `img.crop((x1, y1, x2, y2))`
    - **Pixel access** → `arr[y, x]`
    - **Thresholding** → Turn image into black & white based on pixel values

    ### Example: Thresholding
    ```python
    thresholded = (arr > 128) * 255
    Image.fromarray(thresholded.astype("uint8")).show()
    ```

    ### Why This Matters for AI/ML
    - Image classifiers don’t "see" pictures like humans — they only see numbers.
    - Converting an image into an array is the first step for any AI/ML pipeline.
    - Preprocessing (resize, normalize, grayscale) makes training faster and more accurate.

    ---
    **Further Reading:**
    - Pillow Docs → [https://pillow.readthedocs.io/](https://pillow.readthedocs.io/)
    - scikit-image Tutorials → [https://scikit-image.org/docs/stable/](https://scikit-image.org/docs/stable/)
    """
    )
    return


@app.cell(hide_code=True)
def intro_ml(mo):
    mo.md(
        r"""
    ## 3.2 Introduction to Machine Learning Concepts
    We'll learn:
    - What is ML (supervised vs unsupervised)
    - Typical ML workflow:
      - dataset → split → train → evaluate → predict
    - Why ML needs lots of data (setting realistic expectations)
    """
    )
    return


@app.cell
def regression_example():
    import pandas as pd
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import mean_squared_error

    # Example dataset: Rainfall vs Yield
    regression_data = {
        "Rainfall": [1200, 1350, 1100, 1400, 1500, 1600],
        "Yield": [3.5, 4.0, 3.2, 4.3, 4.6, 5.0],
    }
    regression_df = pd.DataFrame(regression_data)

    X_vals = regression_df[["Rainfall"]]
    y_vals = regression_df["Yield"]

    # Train/test split
    X_train_vals, X_test_vals, y_train_vals, y_test_vals = train_test_split(
        X_vals, y_vals, test_size=0.2, random_state=42
    )

    # Train model
    regression_model = LinearRegression()
    regression_model.fit(X_train_vals, y_train_vals)

    # Predict
    y_preds = regression_model.predict(X_test_vals)

    # Evaluate
    mse_result = mean_squared_error(y_test_vals, y_preds)

    print(f'Mean squared error: {mse_result}')
    return


@app.cell(hide_code=True)
def exercise_ml(mo):
    mo.md(
        r"""
    ### Exercise
    1. Create your own small dataset (e.g., `study_hours` vs `exam_score`).  
    2. Split into train/test.  
    3. Train a regression model.  
    4. Evaluate with **Mean Squared Error**.  

    **Helpful link:** [Scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
    """
    )
    return


@app.cell(hide_code=True)
def references_day3(mo):
    mo.md(
        r"""
    ## References & Resources
    - Pillow Documentation → [https://pillow.readthedocs.io/](https://pillow.readthedocs.io/)
    - NumPy Quickstart → [https://numpy.org/doc/stable/user/quickstart.html](https://numpy.org/doc/stable/user/quickstart.html)
    - scikit-learn User Guide → [https://scikit-learn.org/stable/user_guide.html](https://scikit-learn.org/stable/user_guide.html)
    """
    )
    return


if __name__ == "__main__":
    app.run()

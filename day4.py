# Day 4: Machine Learning in Practice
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
def classification_lesson(mo):
    mo.md(
        r"""
    ## 4.1 Classification Tasks (Concepts)

    ### What is Classification?
    - In regression → we predict a **number** (e.g., rainfall, yield).
    - In classification → we predict a **category/label** (e.g., healthy vs sick plant).

    ### Examples of Classification
    - Email → spam or not spam  
    - Coconut → young, mature, overripe  
    - Medical → disease present or absent  

    ### Common Algorithms
    - **Logistic Regression** → Good for binary classification  
    - **Decision Trees** → Human-readable rules  
    - **Random Forests** → Many trees working together  
    - **Support Vector Machines (SVM)** → Good for clear boundaries  
    - **Neural Networks** → Powerful but complex  

    ---
    **Key Idea:**  
    - Features (X) → the measurable input (like rainfall, size, color).  
    - Labels (y) → the category you want to predict.  

    Example:  
    - X = [weight, size, color_value]  
    - y = ["young", "mature", "overripe"]  

    The model learns to map **X → y**.
    """
    )
    return


@app.cell
def classification_example():
    import pandas as pd
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score, confusion_matrix

    # Example dataset: Plant height & color index → healthy or diseased
    clf_data = {
        "Height": [20, 22, 19, 30, 28, 33, 45, 47, 43, 50],
        "ColorIndex": [0.8, 0.85, 0.78, 0.9, 0.95, 1.1, 1.2, 1.25, 1.3, 1.35],
        "Label": [0, 0, 0, 0, 0, 1, 1, 1, 1, 1],  # 0=Healthy, 1=Diseased
    }
    clf_df = pd.DataFrame(clf_data)

    X_clf = clf_df[["Height", "ColorIndex"]]
    y_clf = clf_df["Label"]

    # Train/test split
    X_train_clf, X_test_clf, y_train_clf, y_test_clf = train_test_split(
        X_clf, y_clf, test_size=0.3, random_state=42
    )

    # Train Logistic Regression
    clf_model = LogisticRegression()
    clf_model.fit(X_train_clf, y_train_clf)

    # Predict
    y_pred_clf = clf_model.predict(X_test_clf)

    # Evaluate
    acc_clf = accuracy_score(y_test_clf, y_pred_clf)
    cm_clf = confusion_matrix(y_test_clf, y_pred_clf)

    # Print results
    print("=== Sample Dataset ===")
    print(clf_df.head(), "\n")
    print("=== Predictions ===")
    print("True Labels:", list(y_test_clf.values))
    print("Predicted Labels:", list(y_pred_clf), "\n")
    print("=== Evaluation ===")
    print(f"Accuracy: {acc_clf:.2f}")
    print("Confusion Matrix:\n", cm_clf)

    return


@app.cell(hide_code=True)
def nn_lesson(mo):
    mo.md(
        r"""
    ## 4.3 Neural Network Basics

    ### What is a Neural Network?
    - Inspired by how the human brain works  
    - Consists of **layers of neurons** that transform data step by step  
    - Good for **complex data** like images, speech, and text  

    ### Structure
    - **Input Layer** → raw features (pixels, measurements, etc.)  
    - **Hidden Layers** → extract patterns (e.g., edges in an image)  
    - **Output Layer** → final prediction (class labels or values)  

    ### Example (Simple)
    Predict if a fruit is an apple or banana:
    - Input: [weight, color, length]  
    - Hidden layers learn **nonlinear patterns**  
    - Output: "Apple" or "Banana"  

    ### Why Neural Networks?
    - **Flexible**: can learn almost any function  
    - **Powerful**: state-of-the-art in vision, NLP, speech  
    - **Scales well** with large datasets  

    ---
    **Note for learners:**  
    Implementing neural nets from scratch is heavy. Instead, we often use frameworks like:
    - **scikit-learn** (basic NN: `MLPClassifier`)
    - **PyTorch** or **TensorFlow** (deep learning, advanced)

    In this course, we’ll keep it simple → focus on **concepts** and light demos.
    """
    )
    return


@app.cell(hide_code=True)
def exercise_day4(mo):
    mo.md(
        r"""
    ### Exercise: Try Your Own Classification
    1. Create a dataset (e.g., `hours_slept` vs `exam_passed` → 1 or 0).  
    2. Train a **Logistic Regression** or **Decision Tree** model.  
    3. Test and evaluate using **accuracy**.  
    4. Bonus: Try changing the dataset to see how accuracy changes.  

    **Helpful link:** [Scikit-learn Classification Guide](https://scikit-learn.org/stable/supervised_learning.html#supervised-learning)
    """
    )
    return


@app.cell(hide_code=True)
def references_day4(mo):
    mo.md(
        r"""
    ## References & Resources
    - scikit-learn Classification → [https://scikit-learn.org/stable/supervised_learning.html](https://scikit-learn.org/stable/supervised_learning.html)  
    - Logistic Regression Guide → [https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression)  
    - Neural Networks Basics (short intro) → [https://sklearn.org/stable/modules/neural_networks_supervised.html](https://scikit-learn.org/stable/modules/neural_networks_supervised.html)
    """
    )
    return


if __name__ == "__main__":
    app.run()

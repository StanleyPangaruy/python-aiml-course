# Day 5: Deep Learning & CNNs (Conceptual Introduction + Demo)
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
def cnn_lesson(mo):
    mo.md(
        r"""
    ## 5.1 Deep Learning & CNNs (Conceptual Introduction)

    ### Why Deep Learning?
    - Works very well for **images, audio, and text**
    - Learns patterns **automatically** (edges, shapes, textures)
    - Outperforms traditional ML when lots of data is available

    ### Convolutional Neural Networks (CNNs)
    - Special type of neural network for **image data**
    - Uses **convolution filters** to detect patterns:
      - Early layers: edges, colors
      - Deeper layers: textures, shapes
      - Final layers: objects

    ### Structure of a CNN
    1. **Input Layer** → raw pixels
    2. **Convolutional Layers** → detect patterns
    3. **Pooling Layers** → reduce size (keep important info)
    4. **Fully Connected Layers** → make the final decision
    5. **Output Layer** → class label (e.g., cat, dog, coconut stage)

    ---
    ### Transfer Learning
    - Instead of training from scratch, we use a **pretrained CNN**
    - Example: ResNet, VGG, MobileNet (trained on ImageNet)
    - We "transfer" the knowledge to our own dataset (fine-tuning)

    ---
    **Key Idea:** CNNs are powerful, but they need:
    - Lots of data
    - High compute power (GPUs)
    - Good preprocessing

    For beginners, it's enough to **understand the concept** and try small demos.
    """
    )
    return


@app.cell
def cnn_demo():
    import matplotlib.pyplot as plt
    from sklearn.datasets import load_digits
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score

    # Load small image dataset (8x8 digit images)
    digits = load_digits()
    X = digits.images
    y = digits.target

    # Flatten images (64 features per sample)
    n_samples = len(X)
    X_flat = X.reshape((n_samples, -1))

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X_flat, y, test_size=0.3, random_state=42
    )

    # Train simple classifier (not a real CNN, but works on images)
    clf = LogisticRegression(max_iter=5000)
    clf.fit(X_train, y_train)

    # Predict
    y_pred = clf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    # Show some images
    fig, axes = plt.subplots(1, 5, figsize=(10, 3))
    for i, ax in enumerate(axes):
        ax.imshow(X_test[i].reshape(8, 8), cmap="gray")
        ax.set_title(f"Pred: {y_pred[i]}")
        ax.axis("off")
    plt.show()

    print("Digits Dataset Classification Accuracy:", round(acc, 2))

    return


@app.cell(hide_code=True)
def outcomes_day5(mo):
    mo.md(
        r"""
    ## Wrap-up: What You Learned

    By the end of this 5-day course, you can:
    - Write and debug basic Python programs
    - Use lists, dicts, and loops for problem-solving
    - Work with data using **NumPy** and **Pandas**
    - Create plots with **Matplotlib** and **Seaborn**
    - Understand how images are represented as data
    - Train and evaluate simple ML models
    - Explain how CNNs work for images
    - Run small demos with image classification

    ---
    ## Next Steps (Self-Study)
    - Learn more about **deep learning** with frameworks:
      - [Keras CNN Examples](https://keras.io/examples/vision/)
      - [PyTorch Tutorials](https://pytorch.org/tutorials/)
      - [fast.ai Practical Deep Learning](https://course.fast.ai/)
    - Practice on real datasets (e.g., [Kaggle](https://www.kaggle.com/))
    - Try transfer learning with a pretrained model (MobileNet, ResNet, etc.)
    """
    )
    return


if __name__ == "__main__":
    app.run()

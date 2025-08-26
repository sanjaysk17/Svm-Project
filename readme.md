Iris Flower Prediction using Support Vector Machine (SVM)

My app link: https://your-svm-app-link

This project uses Support Vector Machine (SVM) to predict Iris flower species based on sepal and petal measurements.
The dataset used is Iris.csv, and all steps are implemented in project.ipynb.

🌍 Project Scenario

A botanist wants to classify Iris flowers into three species:

🌱 Setosa

🌿 Versicolor

🌸 Virginica

The classification is based on:

    Sepal Length (cm)
    Sepal Width (cm)
    Petal Length (cm)
    Petal Width (cm)

🔍 Exploratory Data Analysis (EDA)

We explored the dataset and visualized feature distributions:

1️⃣ Sepal Length Distribution

![Sepal Length (cm)](output2.png)

2️⃣ Sepal Width Distribution

![Sepal Width (cm)](output1.png)


3️⃣ Petal Length Distribution

![Petal Length (cm)](output.png)

4️⃣ Petal Width Distribution

![Petal Width (cm)](output3.png)

🤖 Model Training

Used SVM Classifier with RBF Kernel

Split dataset into Train & Test sets

Applied StandardScaler for normalization

Tuned hyperparameters using GridSearchCV

📏 Model Evaluation

✅ Accuracy: 97%

✅ Confusion Matrix: Most predictions correct (diagonal dominance)

✅ Precision & Recall: Excellent for all three species

🖥️ Streamlit App

Interact with the Iris Prediction App here:

![App Screen Shot](apppicture.png)

📈 Results

🔹 SVM achieved high accuracy with robust generalization

🔹 Effective for real-time classification

🔹 Clear decision boundaries between classes

📝 Conclusion

Support Vector Machine proved to be a powerful classifier for the Iris dataset.
It can handle non-linear data effectively and perform accurate classification.

✨ Developed as part of a Machine Learning Classification Task using SVM 🚀
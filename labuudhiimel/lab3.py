import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn import metrics

#CSV файл унших
col_names = ['pregnant', 'glucose', 'bp', 'skin', 'insulin',
             'bmi', 'pedigree', 'age', 'label']
pima = pd.read_csv("pima-indians-diabetes.csv", header=None, names=col_names)

#Шинж чанар ба ангиллын хувьсагч
feature_cols = ['pregnant', 'insulin', 'bmi', 'age', 'glucose', 'bp', 'pedigree']
X = pima[feature_cols]
y = pima['label']

#Train/Test хуваалт
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)

#Decision Tree
clf_tree = DecisionTreeClassifier(random_state=1)
clf_tree.fit(X_train, y_train)
y_pred_tree = clf_tree.predict(X_test)
acc_tree = metrics.accuracy_score(y_test, y_pred_tree)

#KNN
clf_knn = KNeighborsClassifier(n_neighbors=10)
clf_knn.fit(X_train, y_train)
y_pred_knn = clf_knn.predict(X_test)
acc_knn = metrics.accuracy_score(y_test, y_pred_knn)

#Монгол хэл дээр зөвхөн accuracy-г хэвлэх
print("=====================================")
print("Моделийн нарийвчлал (Accuracy)")
print("=====================================")
print(f"Шийдвэрийн мод: {acc_tree*100:.2f}%")
print(f"KNN загвар   : {acc_knn*100:.2f}%")

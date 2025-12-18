# 1. Сангуудыг импортлох
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt

# 2. Өгөгдлийг ачаалах
df = pd.read_csv("IMDb_Top_5000_Movies.csv")  # Файлын нэрийг зааврын дагуу тохируулна

# 3. Гол үзүүлэлтүүдийг сонгох
df = df[['Genre', 'Budget', 'Gross', 'IMDB_Rating']]

# 4. Зорилтот хувьсагч үүсгэх: Амжилттай кино
df['Success'] = df['IMDB_Rating'].apply(lambda x: 1 if x > 7 else 0)

# 5. Хоосон утгуудыг устгах
df.dropna(inplace=True)

# 6. Ангилсан өгөгдлийг кодлох (Genre)
le = LabelEncoder()
df['Genre_Code'] = le.fit_transform(df['Genre'])

# 7. X болон y-г тодорхойлох
X = df[['Genre_Code', 'Budget', 'Gross']]
y = df['Success']

# 8. Өгөгдлийг 80:20 харьцаатай хуваах
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 9. Шийдвэрийн модны загвар сургах (энтропи ашиглах)
model = DecisionTreeClassifier(criterion='entropy', max_depth=4)
model.fit(X_train, y_train)

# 10. Шийдвэрийн модыг дүрслэх
plt.figure(figsize=(16,10))
plot_tree(model, feature_names=X.columns, class_names=['Амжилтгүй', 'Амжилттай'], filled=True)
plt.title("Шийдвэрийн модны дүрслэл")
plt.show()

# 11. Нарийвчлалын шалгалт
accuracy = model.score(X_test, y_test)
print(f"Загварын нарийвчлал: {accuracy:.2f}")

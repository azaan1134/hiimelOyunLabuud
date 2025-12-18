import cv2
import numpy as np
from sklearn.cluster import KMeans
from matplotlib import pyplot as plt

# 1. Зургыг унших

image = cv2.imread("test2.png")                # OpenCV ashiglan zurgiig unshij
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)  # cvtColor ashiglan hurvuulj BGR -> RGB

# 2. Өнгөний тоог багасгах (кластеринг)

num_colors = 16                              # zuragt bga buh ungiig 16ungund bagtaaj tuluululne
pixels = image.reshape(-1, 3)               # buh pixel-g neg egneeni ugugdliin tsuvaa bolgon huvirgana

kmeans = KMeans(n_clusters=num_colors, random_state=42) #ur dung togtvortoi bailgahin tuld random state ugnu
kmeans.fit(pixels)                          # buleg buriin dundaj ungu oloh
new_colors = kmeans.cluster_centers_[kmeans.labels_]  # Пиксел бүрийг өөрийн бүлгийн дундаж өнгөөр солино.
new_image = new_colors.reshape(image.shape).astype(np.uint8)

# 3. Зургийн чанарыг сайжруулах (contrast нэмэх)

def enhance_contrast(img, alpha=1.5, beta=0): #todosgogch nemegduulne
    """
    img: Зураг (numpy array)
    alpha: Тодосгогч коэффициент (1.0 хэвийн, >1 илүү тод)
    beta: Бүдэг/тодруулах утга (0 хэвийн) #Нэмэлт гэрэл нэмэх
    """
    return cv2.convertScaleAbs(img, alpha=alpha, beta=beta) #uint8 (0–255) формат руу хөрвүүлнэ.

enhanced_image = enhance_contrast(new_image, alpha=1.5, beta=0)

# 4. Үр дүнг харуулах

plt.figure(figsize=(12,6))

plt.subplot(1,3,1)
plt.title("Original")
plt.imshow(image)
plt.axis('off')

plt.subplot(1,3,2)
plt.title("Reduced Colors")  # Өнгө багасгасан
plt.imshow(new_image)
plt.axis('off')

plt.subplot(1,3,3)
plt.title("Enhanced Contrast")  # Өнгө багасгаж, contrast нэмсэн
plt.imshow(enhanced_image)
plt.axis('off')

plt.show()

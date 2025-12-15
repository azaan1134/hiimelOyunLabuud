import random
import matplotlib.pyplot as plt
#togtmol ur duntei
random.seed(42)

#Өгөгдөл
data = []

for _ in range(25):
    data.append([random.uniform(2, 4), random.uniform(2, 4)])

for _ in range(25):
    data.append([random.uniform(8, 10), random.uniform(2, 4)])

for _ in range(25):
    data.append([random.uniform(2, 4), random.uniform(8, 10)])

for _ in range(25):
    data.append([random.uniform(8, 10), random.uniform(8, 10)])


#Кластер
k = 4
centroids = [
    [3, 3],  
    [9, 3], 
    [3, 9],  
    [9, 9]    
]


#jagsaaltand tseguudig huviarlana
clusters = [[] for _ in range(k)]
    
    # Цэг бүрийг хамгийн ойр төвд хуваарилах
for point in data:
        distances = [((point[0] - c[0])**2 + (point[1] - c[1])**2) for c in centroids]
        min_index = distances.index(min(distances))
        clusters[min_index].append(point)
    

# хэвлэх
for i, cluster in enumerate(clusters):
    print(f"Кластер {i+1}: {cluster}")
    print(f"Төв: {centroids[i]}")

# харуулах
colors = ['red', 'blue', 'green', 'purple', 'orange', 'yellow']
for i, cluster in enumerate(clusters):
    xs = [p[0] for p in cluster]
    ys = [p[1] for p in cluster]
    plt.scatter(xs, ys, color=colors[i], label=f'Cluster {i+1}')
    plt.scatter(centroids[i][0], centroids[i][1], color='black', marker='x', s=100)

plt.title("K-Means кластерлал (цэвэр Python)")
plt.legend()
plt.grid(True)
plt.show()

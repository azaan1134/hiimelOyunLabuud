listOne = [3, 6, 9, 12, 15, 18, 21]  
listTwo = [4, 8, 12, 16, 20, 24, 28]

odd_index_elements = listOne[1::2]
even_value_elements = [item for item in listTwo if item % 2 == 0]
listThree = odd_index_elements + even_value_elements

print("Эхний жагсаалт (listOne):", listOne)
print("Хоёр дахь жагсаалт (listTwo):", listTwo)
print("listOne-ийн сондгой индекс дээрх элементүүд:", odd_index_elements)
print("listTwo-ийн тэгш утгатай элементүүд:", even_value_elements)
print("Нийт жагсаалт (listThree):", listThree)

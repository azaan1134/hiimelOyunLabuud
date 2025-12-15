from collections import deque

# Гараас анхны жагсаалтыг авна
my_numbers = input("Тоонуудыг space-ээр тусгаарлан оруулна уу: ")
# '1 2 3 4 5' → [1, 2, 3, 4, 5]
my_numbers = [int(x) for x in my_numbers.split()]

# Буурах эрэмбээр жагсаалтыг гаргана
sorted_list_desc = sorted(my_numbers, reverse=True)

# deque үүсгэнэ
desc_deque = deque(sorted_list_desc)

print(f"Анхны тоонууд: {my_numbers}")
print(f"Буурах эрэмбээрх deque: {desc_deque}")

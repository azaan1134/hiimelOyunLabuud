class Stack:
    def __init__(self):
        self._items = []

    def push(self, element):
        self._items.append(element)
        print(f"Элемент '{element}' стек дээр нэмэгдлээ.")

    def pop(self):
        if not self.is_empty():
            element = self._items.pop()
            print(f"Pop хийсэн элемент: {element}")
            return element
        else:
            print("Алдаа: Стек хоосон байна, pop хийх боломжгүй.")
            return None

    def top(self):
        if not self.is_empty():
            print(f"Дээд элемент: {self._items[-1]}")
            return self._items[-1]
        else:
            print("Алдаа: Стек хоосон байна, top харах боломжгүй.")
            return None

    def length(self):
        return len(self._items)

    def is_empty(self):
        return len(self._items) == 0

    def __str__(self):
        return f"Stack (дээд тал баруунд): {self._items}"


def print_menu():
    print("""
----------------------------------------
Стек Команд Туршилт (LIFO)
----------------------------------------
Командууд:
  push <утга>   - Стек дээр элемент нэмэх
  pop           - Дээд элементийг авах
  top           - Дээд элементийг харах
  is_empty      - Стек хоосон эсэх
  length        - Стекийн хэмжээ
  menu          - Энэ цэсийг дахин харуулах
  exit          - Програмыг дуусгах
----------------------------------------
""")


def stack_command_test():
    stack = Stack()
    print_menu()  # Анх харуулна

    while True:
        user_input = input("Команд: ").strip()
        if not user_input:
            continue

        parts = user_input.split()
        command = parts[0].lower()

        if command == "exit":
            print("Програмыг дуусгалаа.")
            break
        elif command == "menu":
            print_menu()
        elif command == "push":
            if len(parts) < 2:
                print("!!! push командыг ашиглахдаа утга заавал оруулна уу !!!")
                continue
            value = " ".join(parts[1:])
            stack.push(value)
        elif command == "pop":
            stack.pop()
        elif command == "top":
            stack.top()
        elif command == "is_empty":
            print("Стек хоосон уу?:", stack.is_empty())
        elif command == "length":
            print("Стекийн хэмжээ:", stack.length())
        else:
            print("!!! Буруу команд !!!")

        print("Одоо стек:", stack)
        print("----------")


if __name__ == "__main__":
    stack_command_test()

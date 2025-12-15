class Environment:
    def __init__(self, grid):
        self.grid = grid  # 2D матрикс дүрслэл
        self.score = 0
        self.dog_position = (0, 0)  # Эхний байрлал
        
    def display(self):
        for row in self.grid:
            print(row)
        print(f"Оноо: {self.score}")
        print(f"Нохойны байрлал: {self.dog_position}")
    
    def move_dog(self, direction):
        x, y = self.dog_position
        if direction == 'up' and x > 0:
            x -= 1
        elif direction == 'down' and x < len(self.grid) - 1:
            x += 1
        elif direction == 'left' and y > 0:
            y -= 1
        elif direction == 'right' and y < len(self.grid[0]) - 1:
            y += 1
        else:
            print("Хөдөлгөөн боломжгүй!")
            return
        
        self.dog_position = (x, y)
        found_bone = self.check_for_bone()
        
        if not found_bone:
            self.score -= 1
            print("Яс олдсонгүй. Оноо 1-аар хасагдлаа.")
        
        # Ясны үлдэгдэл шалгах
        if not any('bone' in row for row in self.grid):
            print(f"Бүх ясыг амжилттай оллоо! Таны нийт оноо: {self.score}")
            exit()
    
    def check_for_bone(self):
        x, y = self.dog_position
        if self.grid[x][y] == 'bone':
            print("Нохой яс оллоо!")
            self.score += 10
            self.grid[x][y] = 'empty'  # яс авсан тул устгана
            return True
        return False
    
    def add_bone(self, position):
        x, y = position
        self.grid[x][y] = 'bone'
        
    def remove_bone(self, position):
        x, y = position
        if self.grid[x][y] == 'bone':
            self.grid[x][y] = 'empty'


# Орчныг үүсгэх
grid = [
    ['empty', 'empty', 'bone'],
    ['empty', 'empty', 'empty'],
    ['bone', 'empty', 'empty']
]

env = Environment(grid)

# Программыг давталттайгаар ажиллуулах хэсэг
while True:
    env.display()
    direction = input("Нохойг хаашаа хөдөлгөх вэ? (up/down/left/right эсвэл exit гарах): ").lower()
    if direction == 'exit':
        print("Төгсөв.")
        break
    elif direction in ['up', 'down', 'left', 'right']:
        env.move_dog(direction)
    else:
        print("Зөв зам оруулна уу (up, down, left, right, exit)")
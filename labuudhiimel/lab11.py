import random

def run(n=5, k=2):
    lives = k
    total_cycles = 0
    random.seed(42)  # Давтагдах үр дүн авахын тулд (шалгахад хялбар)
    while lives > 0:
        total_cycles += 1
        print(f"\n=== Цикл {total_cycles} ===")
        rooms = [random.choice(['food', 'bed', 'toy', 'empty']) for _ in range(n)]
        fed = False
        consecutive_empty = 0
        previous_was_food = False
        died = False
        for pos in range(n):
            if died:
                break
            room = rooms[pos]
            print(f"Өрөө {pos+1}: {room}")
            if room == 'empty':
                consecutive_empty += 1
                if consecutive_empty > 1:
                    print("Хоосон дараалал! Үхэв.")
                    lives -= 1
                    died = True
                previous_was_food = False
            elif room == 'food':
                if not fed:
                    fed = True
                print("Идэв.")
                previous_was_food = True
                consecutive_empty = 0
            elif room == 'bed':
                if previous_was_food:
                    print("Идсэний дараа унтах гэв! Үхэв.")
                    lives -= 1
                    died = True
                else:
                    print("Унтав.")
                consecutive_empty = 0
                previous_was_food = False
            elif room == 'toy':
                if not fed:
                    print("Идээгүй тоглох гэв! Үхэв.")
                    lives -= 1
                    died = True
                else:
                    print("Тоглов.")
                consecutive_empty = 0
                previous_was_food = False
        if not died:
            print("Цикл амжилттай дуусав.")
        else:
            print(f"Цикл дунд үхэв. Үлдсэн амь: {lives}")
    print(f"\nТоглоом дуусав. Нийт цикл: {total_cycles}, амь дуусав.")

if __name__ == "__main__":
    run()
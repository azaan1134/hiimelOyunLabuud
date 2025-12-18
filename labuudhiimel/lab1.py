import random

ROOM_FEATURES = ["хоол", "ор", "тоглоом", "хоосон"]
ROWS = 3
COLS = 4
DOG_LIVES = 3

def generate_grid(rows, cols):
    return [[random.choice(ROOM_FEATURES) for _ in range(cols)] for _ in range(rows)]

def dog_agent(room, ate_last, played_last):
    alive = True
    action = "NO_ACTION"

    if room == "хоол":
        action = "Идсэн"
        ate_last = True
        played_last = False
    elif room == "тоглоом":
        if not ate_last:
            alive = False
            action = "Үхлээ (идээгүй тоглосон)"
        else:
            action = "Тоглосон"
            played_last = True
    elif room == "ор":
        if ate_last:
            alive = False
            action = "Үхлээ (идэж унтсан)"
        else:
            action = "Унтсан"
            ate_last = False
            played_last = False
    elif room == "хоосон":
        alive = False
        action = "Үхлээ (хоосон өрөө)"

    return action, ate_last, played_last, alive

def run_dog_agent_grid(rows, cols, dog_lives):
    grid = generate_grid(rows, cols)
    ate_last = False
    played_last = False
    lives = dog_lives
    round_num = 1

    print(f"Нохойны агент {rows}x{cols} өрөөнөөр дамжин ажиллана, амь: {dog_lives}")

    while lives > 0:
        print(f"\n=== Тойрог {round_num} ===")
        for r in range(rows):
            for c in range(cols):
                room = grid[r][c]
                action, ate_last, played_last, alive = dog_agent(room, ate_last, played_last)
                print(f"Өрөө ({r+1},{c+1}) [{room}]: {action}")
                if not alive:
                    lives -= 1
                    print(f"Нохой үхлээ! Үлдсэн амь: {lives}")
                    if lives == 0:
                        print("Бүх амь дууслаа. Тоглоом дууслаа.")
                        return
        grid = generate_grid(rows, cols)
        round_num += 1

if __name__ == "__main__":
    run_dog_agent_grid(ROWS, COLS, DOG_LIVES)

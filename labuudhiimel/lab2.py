# Goal-based Agent: Эрчим хүч хэмнэх

DESIRED_TEMP = 22
MIN_LIGHT = 30

def energy_saving_agent(light_level, room_temp):
    """
    Агент зорилго: Эрчим хүч хэмнэх
    Орчин:
        light_level: гэрлийн түвшин 0-100
        room_temp: өрөөний температур
    Үйлдэл:
        гэрлийг асаах/унтраах
        халаалтыг нэмэх/буурах/хүчдэл хэвээр
    """
    actions = []

    # Халаалт зохицуулах
    if room_temp < DESIRED_TEMP:
        actions.append("Халаалтыг нэмэх")
    elif room_temp > DESIRED_TEMP:
        actions.append("Халаалтыг бууруулах")
    else:
        actions.append("Халаалт хэвээр")

    # Гэрэл зохицуулах
    if light_level < MIN_LIGHT:
        actions.append("Гэрлийг асаах")
    else:
        actions.append("Гэрлийг унтраах")

    return actions

# Туршилт
print("Goal-based Agent: Эрчим хүч хэмнэх робот")
while True:
    try:
        inp = input("\nГарахын тулд 'exit', эсвэл гэрлийн түвшин болон температур оруулна уу (жишээ: 20 18): ")
        if inp.lower() == 'exit':

            print("Дууслаа.")
            break
        light, temp = map(float, inp.split())
        act = energy_saving_agent(light, temp)
        print(f"Орчны мэдрэхүйн утгууд -> Гэрэл: {light}, Температур: {temp}")
        print(f"Агентын үйлдэл: {act}")
    except ValueError:
        print("Алдаа: 2 тоон утга оруулна уу (гэрэл, температур) эсвэл 'exit'.")

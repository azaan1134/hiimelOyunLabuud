
FIRE_THRESHOLD = 50 
SAFE_ZONE_MAX = 30 # Хэвийн бүсийн дээд хязгаар

def fire_robot_agent_by_temp(temperature):

    if temperature > FIRE_THRESHOLD:
        return "Гал дээр ус цац!"
    
    elif temperature > SAFE_ZONE_MAX:
        #Анхааруулах(30°C - 50°C)
        return "Анхааруулж, нөхцөл байдлыг ажигла"
    
    else:
        return "NO_ACTION (Хэвийн)"

print("Simple Reflex Agent: Гал Унтраах Робот")
print(f"Робот 50°C-аас дээш үед ГАЛ гарсан гэж үзнэ.")

while True:
    try:
        user_input = input("\nОрчны температурыг (°C) оруулна уу (Гарахын тулд 'exit'): ")
        
        if user_input.lower() in ['exit']:
            print("\nДууслаа.")
            break
            
        temperature = float(user_input) 
        action = fire_robot_agent_by_temp(temperature)
        print(f"Мэдрэгдэх нь:{temperature}°C")
        print(f"Роботын үйлдэл:{action}")

    except ValueError:
        print("Алдаа: Та зөвхөн тоон утга эсвэл 'exit' гэсэн тушаал оруулна уу.")
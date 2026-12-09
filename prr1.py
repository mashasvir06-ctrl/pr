def get_valid_input(prompt, input_type=float, min_value=0):
    while True:
        try:
            user_input = input(prompt).strip()
            
            if input_type == str:
                if not user_input:
                    print("Ошибка: Название товара не может быть пустым. Попробуйте снова.")
                    continue
                return user_input
            
            value = input_type(user_input)
            if value < min_value:
                print(f"Ошибка: Значение не может быть меньше {min_value}. Попробуйте снова.")
                continue
            return value
            
        except ValueError:
            print("Ошибка: Некорректный формат данных. Пожалуйста, введите число.")

def calculate_discount(total_cost):
    if 5000 <= total_cost <= 9999:
        return 5
    elif 10000 <= total_cost <= 14999:
        return 10
    elif total_cost >= 15000:
        return 15
    else:
        return 0

def main():
    print("ПРОГРАММА РАСЧЁТА СТОИМОСТИ ПОКУПКИ")
    
    name = get_valid_input("Введите название товара: ", input_type=str)
    price = get_valid_input("Введите цену товара: ", input_type=float, min_value=0)
    quantity = get_valid_input("Введите количество товара: ", input_type=int, min_value=1)
    
    cost = price * quantity
    
    discount = calculate_discount(cost)
    
    d = cost * (discount / 100)
    final = cost - d
    
    print("РЕЗУЛЬТАТЫ РАСЧЕТА")
    print(f"Товар: {name}")
    print(f"Цена за 1 шт: {price:.2f}")
    print(f"Количество: {quantity}")
    print(f"Исходная стоимость: {cost:.2f}")
    print(f"Скидка в процентах: {discount}%")
    print(f"Скидка в рублях: {d:.2f}")
    print(f"Итоговая цена: {final:.2f}")

if __name__ == "__main__":
    main()
def get_valid_input(prompt, cast_type, error_message):
    
    while True:
        try:
            user_input = input(prompt)
            value = cast_type(user_input)
            if value < 0:
                print("Ошибка: Значение не может быть отрицательным. Попробуйте снова.")
                continue
            return value
        except ValueError:
            print(error_message)

def calculate_discount(total_cost):
    
    if 5000 <= total_cost <= 9999:
        return 5
    elif 10000 <= total_cost <= 14999:
        return 10
    elif total_cost >= 15000:
        return 15
    else:
        return 0

def format_num(num):
    return int(num) if num.is_integer() else num

def main():
    print("Программа расчёта стоимости покупки")
    
    total_purchase_cost = 0
    items_count = 0

    while True:
        print(f"\nДобавление товара №{items_count + 1}")
        
        product_name = input("Введите название товара: ")
        
        price = get_valid_input(
            "Введите цену товара: ", 
            float, 
            "Ошибка: Цена должна быть числом."
        )
        
        quantity = get_valid_input(
            "Введите количество товара: ", 
            int, 
            "Ошибка: Количество должно быть целым числом."
        )

        item_total = price * quantity
        total_purchase_cost += item_total
        items_count += 1

        while True:
            add_more = input("\nДобавить ещё один товар? (да/нет): ").strip().lower()
            if add_more in ['да', 'нет']:
                break
            print("Ошибка: Пожалуйста, введите 'да' или 'нет'.")

        if add_more == 'нет':
            break

    print("ИТОГОВЫЙ ЧЕК")
    print(f"Всего добавлено товаров: {items_count}")
    
    discount_percent = calculate_discount(total_purchase_cost)
    discount_amount = total_purchase_cost * (discount_percent / 100)
    final_price = total_purchase_cost - discount_amount

    print(f"Итого (без скидки): {format_num(total_purchase_cost)}")
    print(f"Скидка в процентах: {discount_percent}%")
    print(f"Скидка в рублях: {format_num(discount_amount)}")
    print(f"Итоговая цена: {format_num(final_price)}")

if __name__ == "__main__":
    main()

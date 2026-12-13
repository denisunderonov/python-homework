products = ("яблоко", "банан", "сок")
prices = {"яблоко": 50, "банан": 80, "сок": 100}
cart = []

print("Наш ассортимент: \n")
for item, price in prices.items():
    print(f"{item} - {price}")
print("\n-------------------------------------\n")

for order in range(3):
    choice = input("Ваш выбор: ")
    if choice in products:
        cart.append(choice)
        print(f"Товар - {choice} есть в наличии.")
    else:
        print(f"Товара - {choice} нет в начличии.")
print("\n-------------------------------------\n")
        
print ("\nВаш заказ: ")
for item in cart:
    print(f"{item}")
print("\n-------------------------------------\n")

def total_price(cart, prices):
    total = 0
    for item in cart:
        total += prices[item]
    return total

result = total_price(cart, prices)
print(f"Итог к оплате: {result}")
print("\n-------------------------------------\n")

unique_items = len(set(cart))
print(f"Разные товары: {unique_items}")
products = ["choco", "milk"]
product_prices = [7, 8]

subtotal = 0
payment = 0
total_payment = 0

while True:
    selected_product = input("Enter product name: ")

    if selected_product not in products:
        print("Product not found.")
        continue

    quantity = int(input("Enter quantity: "))

    payment = subtotal

    if selected_product in products:
        product_index = products.index(selected_product)
        price = product_prices[product_index]
        subtotal = price * quantity
        payment = subtotal
        total_payment += payment

    stop = input("Do you want to finish shopping? (yes/no): ")

    if stop == "yes" and total_payment >= 50:
        discount = 5
        total_payment -= discount
        print("Total Payment:", total_payment, "thousand")
        break

    if stop == "yes" and total_payment < 50:
        print("Total Payment:", total_payment, "thousand")
        break

    if stop == "no":
        continue
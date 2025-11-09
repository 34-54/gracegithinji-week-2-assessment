#input collection
product_name=input("Enter the product name:")
product_price=float(input("Enter the product price:"))
#discount determinationbased on the age brackets
if product_price>10000:
    discount=0.20*product_price
    final_price=product_price - discount
    print(f"Hello, the final price for {product_name} after discount is {final_price} KES")
elif 5000<=product_price<=1000:
    discount=0.10*product_price
    final_price=product_price - discount
    print(f"Hello, the final price for {product_name} after discount is {final_price} KES")
else:
    print("no discount")
#output 
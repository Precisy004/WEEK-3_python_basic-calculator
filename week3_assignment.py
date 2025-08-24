def  calculate_discount(price, discount_percent):
    
    if discount_percent >= 20:
         discount_amount = price * (discount_percent / 100)
         final_price = price - discount_amount
         return f" Final price is: {final_price}"
    else: 
        return f" No discount applied. Final price is: {price}"
    
    
price = float(input("Enter the original price: "))

discount_percent = float(input("Enter the discount percentage: "))

print(calculate_discount(price, discount_percent))
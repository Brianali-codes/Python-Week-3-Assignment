#Question one is for making the function.
def calculate_discount(price, discount_percent):
    if discount_percent >= 20 :
        discount = (price - (price * 20/100) )         
        print(discount)
    else:
        print(price)

calculate_discount(100, 10)


#For this functio, when the discount percent is greater than or equal to 20, it applies a 20% discount to the price.
# Otherwise, it returns the original price without any discount.

#Question 2 for requesting user input so we can apply the function

input_price = float(input("Enter the price: "))
input_discount_percent = float(input("Enter the discount percent: "))


print(calculate_discount(input_price, input_discount_percent))




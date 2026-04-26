orderTotal = float(input("Enter order total: "))
isPremium = input("Is premium user? (yes/no): ").lower() == "Yes"

if isPremium:
    shippigCost = 0

elif orderTotal > 20:
    shippingCost = 2

else:
    shipping = 0

print("Shipping cost:", shippingCost)



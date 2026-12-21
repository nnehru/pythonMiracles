print("Welcome to the tip calculator!")
price = float(input("What was the total bill? $"))
tip_percentage = int(input("What percentage tip would you like to give? 10, 12, or 15? "))
num_people = int(input("How many people to split the bill? "))
tip_amount = price * (tip_percentage / 100)
total_bill = price + tip_amount
print(round(total_bill / num_people, 2))


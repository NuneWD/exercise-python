# PYTHON DAY 1 & DAY 2 – 2–3 HOUR EXERCISE SHEET

# DAY 1 – VARIABLES, TYPES, ASSIGNMENT, PRINT

# TASK 1 – VARIABLE 1
name = "Nune Harutyunyan"
age = 39                 
is_student = False      

print(name)
print(age)
print(is_student)


# TASK 2 – VARIABLE 2
city = "Roma"
temperature = 16      
is_sunny = False

print(f"Oggi a {city} ci sono {temperature}°C. Sole? {is_sunny}.")


# TASK 3 – VARIABLE 3
num1 = 12
num2 = 4

_sum = num1 + num2
difference = num1 - num2
product = num1 * num2
division = num1 / num2 

print("Sum:", _sum)
print("Difference:", difference)
print("Product:", product)
print("Division:", division)


# DAY 2 – MORE VARIABLES & PRINT PRACTICE

# TASK 4 – VARIABLE 4
first_name = "Nune"
last_name = "Harutyunyan"
full_name = first_name + " " + last_name

print("Full name:", full_name)


# TASK 5 – VARIABLE 5
price = 22.99     
quantity = 5     
total_cost = price * quantity

print(f"Price: {price}, Quantity: {quantity}, Total cost: {total_cost:.2f}€")


# TASK 6 – VARIABLE 6
length = 5.0
width = 3.0
area = length * width
perimeter = 2 * (length + width)

print(f"Area: {area}")
print(f"Perimeter: {perimeter}")


# TASK 7 – VARIABLE 7
year_of_birth = 1986
current_year = 2025
calculated_age = current_year - year_of_birth

print(f"Born in {year_of_birth}, in {current_year} hai {calculated_age} anni.")


# TASK 8 – VARIABLE 8
product_name = "Cuffie"
product_price = 49.90
in_stock = True

stock_text = "Disponibile" if in_stock else "Esaurito"
print(f"Prodotto: {product_name} | Prezzo: {product_price:.2f}€ | Stato: {stock_text}")


# TASK 9 – VARIABLE 9
kilometers = 10.0
miles = kilometers * 0.62137

print(f"{kilometers} km corrispondono a {miles:.4f} miglia.")


# TASK 10 – VARIABLE 10
hours_worked = 40
hourly_rate = 9.5
weekly_salary = hours_worked * hourly_rate

print(f"Weekly salary: {weekly_salary:.2f}€")



# BONUS PRACTICE

# 1. Create 5 variables of different types and print type() of each.
a = 10               
b = 3.14             
c = "ciao"           
d = True             
e = [1, 2, 3]       

print(type(a), type(b), type(c), type(d), type(e))


# 2. Create a mini bio using variables and print it using ONE print().
name = "Nune Harutyunyan"
age = 39
city = "Rome"
master_degree = "Technology and Management Education"

print(f"{name}, {age} anni, vive a {city} e laurea in {master_degree}.")


# 3. Ask the user to hardcode 3 food items as variables and print them in one line.
food1 = "pizza"
food2 = "gelato"
food3 = "barbecue"

print(food1, food2, food3)

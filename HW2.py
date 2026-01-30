# Diogo Terra Simões da Motta
try:
    gross_salary = float(input("What is your gross salary?"))
    num_children = int(input("How many children do you have?"))

    if gross_salary < 1000:
        income_tax = 0.1
    elif gross_salary < 2000:
        income_tax = 0.12
    elif gross_salary < 4000:
        income_tax = 0.14
    else:
        income_tax = 0.18

    if gross_salary < 2000:
        income_tax -= 0.01 * num_children
    else:
        income_tax -= 0.005 * num_children

    print("Your net salary is", gross_salary*(1-income_tax))

except ValueError:
    print("sorry, but that is not a number")
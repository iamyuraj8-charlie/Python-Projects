def c_to_f(c):
    return (c*9/5)+32
def km_to_mi(km):
    return km*0.621371
def kg_to_pd(kg):
    return kg*2.20462
def table(n):
    for i in range(1,11):
        print(n*i)

while True:
    print("\n-----UNIT CONVERSION MENU-----")
    print("1) celcious to fahrenheit")
    print("2) kilometers to miles")
    print("3) kilogram to pounds")
    print("4) mutiplication table of n from 1 to 10")
    print("5) exit")

    choice = int(input("Enter your Choice: "))

    if choice == 1:
        c = float(input("Enter temperature in Celsius: "))
        print(c, "C", "=", c_to_f(c), "F")
    elif choice == 2:
            km = float(input("Enter distance in kilometers: "))
            print(km, "km", "=", km_to_mi(km), "mi")
    elif choice == 3:
        kg = float(input("Enter weight in kilograms: "))
        print(kg, "kg", "=", kg_to_pd(kg), "lb")
    elif choice == 4:
        n = int(input("Enter your number: "))
        table(n)
    elif choice == 5:
        print("Program ended. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3, 4, 5.")
def addSecurity(func):  # This "func" name is whatever you want to give, it is just a name for the function.
     def wrapper():    # This is "wrapper" name is whatever you want to give, it is just a name for the function.
        print("1.Before the function is called.")
        print("2.Add Helmet, Dashcash, gloves, knee guards, License")
        func()
        print("3.After the function is called.")
        print("4.Secure Driving, Leave all the items")
     return wrapper

@addSecurity
def drive_car():
    print("________Driving the car__________")

drive_car()
#simple error

try:
    print(x)
except NameError:
    print("Name not found or match")

#Division exception
try:
    num=int(input("Enter number: "))
    print(100/num)

except ZeroDivisionError:
    print("Division by zero")

except ValueError:
    print("Valid Error")


#using mulitple exception in one line or one block

try:
    num=int(input("Enter number: "))
    result=100/num
    print(result)

except(ValueError, ZeroDivisionError):
    print("invalid operation")



#using finally

try:
    print("processing transaction")
    amount=int(input())

    if amount>10000:
        print("Transaction Approved")

except:
    print("Transaction failed")

finally:
    print("Thank you")     




#else finally together

try:
    num=int(input("Enter a num") )
    result = 50/ num

except ZeroDivisionError:
    print("cannot divide by zero.")

except ValueError:
    print("Enter only integars")    

else:
    print("Result:", result)

finally:
    print("thank you for using the program.")        

#exeption object

try:
    a=10/0

except ZeroDivisionError as e:
    print("Exception Message: ",e)

#password validation
# 
try:
    password= input("Enter password:")

    if len(password)<8:
        raise ValueError(
            "password must contain at least 8 characters"
        )    

    print("valid password")

except ValueError as e:
    print(e)    


#nested try-except

try:
    num=int(input("enter a number: "))

    try:

        result=100/num
        print(result)

    except ZeroDivisionError:
        print("cannot divide by zero")

except ValueError:
    print("invalid input.")


# DATE 19-06-2026

print("please give a number to continue")
number=int(input());

def check_evenorodd(number):
       if number%2==0:
        print(f"the number {number} is even.")
       else:
        print(f"the number {number} is odd.")


def primecheck(number):
       if number<=1:
        print("not prime")
        
       else:
        for i in range(2,int(number**0.5)+1):
            if number%i==0:
             print("not prime")
             return
        print("is prime")              


def factorialcheck(number):
      if number<0:
          print("operation is not possible")
          return
      result=1

      for i in range(1,number+1):
          result *= i
      print(f"\nthe factorial of {number} is {result}")


print("select to get ahead from options below- \n1.check even or odd. \n2.check prime or not. \n3.find factorial.")
choice=int(input())
if choice==1:
       check_evenorodd(number)
elif choice==2:
       primecheck(number)
elif choice==3:
       factorialcheck(number)
else:
       print("invalid choice") 


# def check_even_or_odd(number):
    # if number % 2 == 0:
        # print(f"\nThe number {number} is Even.")
    # else:
        # print(f"\nThe number {number} is Odd.")


# def check_prime(number):
    # if number <= 1:
        # print(f"\n{number} is not a Prime Number.")
        # return

    # for i in range(2, int(number ** 0.5) + 1):
        # if number % i == 0:
            # print(f"\n{number} is not a Prime Number.")
            # return

    # print(f"\n{number} is a Prime Number.")


# def factorial(number):
    # if number < 0:
        # print("\nFactorial is not defined for negative numbers.")
        # return

    # result = 1

    # for i in range(1, number + 1):
        # result *= i

    # print(f"\nFactorial of {number} is {result}.")


# print("===== NUMBER UTILITY =====")

# number = int(input("Enter a number: "))

# print("\nChoose an option:")
# print("1. Check Even/Odd")
# print("2. Check Prime")
# print("3. Find Factorial")

# choice = int(input("\nEnter your choice: "))

# if choice == 1:
    # check_even_or_odd(number)

# elif choice == 2:
    # check_prime(number)

# elif choice == 3:
    # factorial(number)

# else:
    # print("\nInvalid Choice!")

# print("\nThank you for using Number Utility.")
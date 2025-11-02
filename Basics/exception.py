try:
    a = int(input("Enter a number: "))
    print("You entered:", a)
except:
    print("❌ Invalid input! Please enter a number.")

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
    print("Result:", result)
except ValueError:
    print("❌ Please enter numbers only.")
except ZeroDivisionError:
    print("❌ Cannot divide by zero.")
except Exception as e:
    print("⚠️ Unexpected error:", e)

from django.shortcuts import render
import math

def home(request):
    result = None

    if request.method == "POST":
        num1 = request.POST.get('num1')
        num2 = request.POST.get('num2')
        operation = request.POST.get('operation')

        try:
            num1 = float(num1) if num1 else 0
            num2 = float(num2) if num2 else 0

            if operation == "add":
                result = num1 + num2
            elif operation == "sub":
                result = num1 - num2
            elif operation == "mul":
                result = num1 * num2
            elif operation == "div":
                result = num1 / num2 if num2 != 0 else "Cannot divide by zero"
            elif operation == "sqrt":
                result = math.sqrt(num1)
            elif operation == "power":
                result = math.pow(num1, num2)
            elif operation == "percent":
                result = (num1 / 100) * num2

        except:
            result = "Invalid Input"

    return render(request, 'calculator/home.html', {'result': result})
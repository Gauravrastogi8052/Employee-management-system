from django.http import HttpResponse
import datetime

from django.shortcuts import render

def home(request):
    isActive = True
    if request.method == 'POST':
        check= request.POST.get('check')
        print(check)
        if check is  None:
            isActive = False
        else:
            isActive = True

    date=datetime.datetime.now()
    
    name="John Doe"
    list_items = [
        'WAP to check even or odd',
        'WAP to find the largest of three numbers',
        'WAP to reverse a string',  
        'WAP to check if a number is prime',
        'WAP to calculate factorial of a number',
        'WAP to find the sum of digits of a number',
        'WAP to check if a string is a palindrome',
    ]
    student = {
        'name': 'Alice',
        'age': 20,
        'college': 'XYZ University',
        'city': 'New York',

    }
    data={
        'date': date,
        "isActive": isActive,
        "name": name,
        "list_items": list_items,
        "student": student,
    }

    return render(request, "home.html", data )

def about(request):
    return render(request, "about.html", {"title": "About Us"})

def contact(request):
    return render(request, "contact.html", {"title": "Contact Us"})
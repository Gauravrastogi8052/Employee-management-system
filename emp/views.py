from django.shortcuts import render, redirect
from .models import Emp, Testimonial
from .form import FeedbackForm

# Home page view – All employees list
def emp_home(request):
    emps = Emp.objects.all()
    return render(request, 'emp/home.html', {'emps': emps})


# Add employee view
def add_emp(request):
    if request.method == "POST":
        emp_name = request.POST.get("emp_name")
        emp_id = request.POST.get("emp_id")
        emp_phone = request.POST.get("emp_phone")
        emp_address = request.POST.get("emp_address")
        emp_working = request.POST.get("emp_working")
        emp_department = request.POST.get("emp_department")

        e = Emp(
            name=emp_name,
            emp_id=emp_id,
            phone=emp_phone,
            address=emp_address,
            department=emp_department,
            working=True if emp_working == "on" else False
        )
        e.save()
        return redirect('/emp/home/')

    return render(request, 'emp/add_emp.html')


# Delete employee
def delete_emp(request, emp_id):
    emp = Emp.objects.get(pk=emp_id)
    emp.delete()
    return redirect("/emp/home/")


# Update employee - load form
def update_emp(request, emp_id):
    emp = Emp.objects.get(pk=emp_id)
    return render(request, "emp/update_emp.html", {'emp': emp})


# Update employee - process form
def do_update_emp(request, emp_id):
    if request.method == 'POST':
        emp_name = request.POST.get("emp_name")
        emp_id_temp = request.POST.get("emp_id")
        emp_phone = request.POST.get("emp_phone")
        emp_address = request.POST.get("emp_address")
        emp_working = request.POST.get("emp_working")
        emp_department = request.POST.get("emp_department")

        e = Emp.objects.get(pk=emp_id)
        e.name = emp_name
        e.emp_id = emp_id_temp
        e.phone = emp_phone
        e.address = emp_address
        e.department = emp_department
        e.working = False if emp_working is None else True
        e.save()

    return redirect("/emp/home/")


# Testimonials page
def testimonials(request):
    testi = Testimonial.objects.all()
    return render(request, "emp/testimonials.html", {'testi': testi})



from django.shortcuts import render, redirect
from .models import Emp, Testimonial, Feedback
from .form import FeedbackForm

def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            Feedback.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                feedback=form.cleaned_data['feedback']
            )
            return redirect('feedback_list')
    else:
        form = FeedbackForm()
    return render(request, "emp/feedback.html", {'form': form})

def feedback_list(request):
    feedbacks = Feedback.objects.all()
    return render(request, "emp/feedback_list.html", {'feedbacks': feedbacks})

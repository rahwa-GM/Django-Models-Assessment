from django.shortcuts import render, redirect
from attendance.models import Student


# Create your views here.
def view_attendance(request):
    all_students = Student.objects.all()
    context = {
        'students': all_students 
    }
    return render(request, "view-attendance.html", context)


def add_attendance(request):
    if request.method == "POST":
        body = request.POST
        s_name = body.get('name')
        s_id = body.get('id')
        is_present = bool(body.get('is_present'))
        date = body.get('date')

        new_attendance = Student()
        new_attendance.name = s_name
        new_attendance.student_id = s_id
        new_attendance.is_present = is_present
        new_attendance.date = date
        new_attendance.save()
        return redirect('/')

    return render(request, "add-attendance.html")


def edit_attendance(request, id):
    if request.method == "POST":
        body = request.POST
        edited = Student.objects.get(id = id)
        edited.name = body.get('name')
        edited.student_id = body.get('student_id')
        edited.is_present = bool(body.get('is_present'))
        edited.date = body.get('date')

        edited.save()
        return redirect('/')

def delete_attendance(request, id):
    if request.method == "POST":
        deleted = Student.objects.get(id = id)
        deleted.delete()
        return redirect('/') 
    
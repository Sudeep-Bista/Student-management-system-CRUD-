from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request, "students/student_list.html", {"students": students})

def student_create(request):
    if request.method == "POST":
        Student.objects.create(

            name = request.POST["name"],
            age = request.POST["age"],
            email = request.POST["email"]
        )
        return redirect("student_list")
    return render (request, "students/student_form.html")

# UPDATE
def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.email = request.POST['email']
        student.save()
        return redirect('student_list')

    return render(request, 'students/student_form.html', {'student': student})


# DELETE
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        return redirect('student_list')

    return render(
        request,
        'students/student_confirm_delete.html',
        {'student': student}
    )

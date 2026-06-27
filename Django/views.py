from django.shortcuts import render, redirect
from .forms import StudentForm, StudentModelForm, CourseForm
from .models import Student, Course


def add_student(request):

    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            Student.objects.create(
                name=form.cleaned_data['name'],
                age=form.cleaned_data['age'],
                email=form.cleaned_data['email']
            )

            return redirect('student_list')

    else:
        form = StudentForm()

    return render(request, 'add_student.html', {'form': form})



def add_student_model(request):

    if request.method == "POST":
        form = StudentModelForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentModelForm()

    return render(request, 'add_student_model.html', {'form': form})


def student_list(request):
    students = Student.objects.all()

    return render(request,'student_list.html',{'students': students})


def course_list(request):
    if request.method == "POST":
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("course_list")

    else:
        form = CourseForm()

    courses = Course.objects.all()

    return render(request, "course_list.html", {"form": form, "courses": courses})


def edit_course(request, id):
    course = Course.objects.get(id=id)

    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)

        if form.is_valid():
            form.save()
            return redirect("course_list")

    else:
        form = CourseForm(instance=course)

    return render(request, "edit_course.html", {"form": form})


def delete_course(request, id):
    course = Course.objects.get(id=id)
    course.delete()

    return redirect("course_list")




from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterForm ,StudentForm
from .models import User  
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Course
from .forms import CourseForm
from .models import Endrollment
from django.shortcuts import get_object_or_404

def home(request):
    return render(request, 'home.html')

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful! You can login now.")
            return redirect("login")
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, "Login successful!")

            if user.is_staff:
                return redirect('admin_dashboard')  
            else:
                return redirect('student_dashboard')  

        else:
            messages.error(request, "Invalid username or password.")

    return render(request, "login.html")

def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect("login")

@login_required
def admin_dashboard(request):
    students = User.objects.filter(role='student')
    total_students = students.count()
    return render(request, 'admin_dashboard.html', {
        'students': students,
        'total_students':total_students})


def student_list(request):
    search = request.GET.get('search', '')
    department = request.GET.get('department', 'All Departments')

    students = User.objects.filter(is_staff=False)


    if search:
        students = students.filter(
            Q(username__icontains=search) |
            Q(email__icontains=search) |
            Q(roll_number__icontains=search)
        )

    
    if department != "All Departments":
        students = students.filter(department=department)

   
    paginator = Paginator(students, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

   
    total_students = User.objects.filter(is_staff=False).count()

    
    ai_ml_count = User.objects.filter(department="AI/ML", is_staff=False).count()
    python_count = User.objects.filter(department="Python", is_staff=False).count()
    js_count = User.objects.filter(department="Javascript", is_staff=False).count()
    dotnet_count = User.objects.filter(department="Dotnet", is_staff=False).count()

 
    active_count = User.objects.filter(is_staff=False, is_active=True).count()
    inactive_count = User.objects.filter(is_staff=False, is_active=False).count()

    context = {
        "students": page_obj,
        "page_obj": page_obj,
        "search": search,
        "department": department,

      
        "total_students": total_students,
        "ai_ml_count": ai_ml_count,
        "python_count": python_count,
        "js_count": js_count,
        "dotnet_count": dotnet_count,

        "active_count": active_count,
        "inactive_count": inactive_count,
    }

    return render(request, "students.html", context)

def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.role = "student"
            student.set_password(form.cleaned_data["password"])
            student.save()
            messages.success(request, "Student added successfully!")
            return redirect("student")
        else:
            print(form.errors)
    else:
        form = StudentForm()
    
    return render(request, "students/add_student.html", {"form": form})

def view_student(request, id):
    student = User.objects.get(id=id)
    return render(request, "students/view_student.html", {"student": student})

def edit_student(request, id):
    student = User.objects.get(id=id)

    if request.method == "POST":
        print("hey")
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            student = form.save(commit=False)
            student.role = "student"
            student.save()

            messages.success(request, "Student updated successfully!")
            return redirect("student")
    else:
        form = StudentForm(instance=student)

    return render(request, "students/edit_student.html", {"form": form})

def delete_student(request, id):
    student = User.objects.get(id=id)
    student.delete()
    messages.success(request, "Student deleted successfully!")
    return redirect("student")


def course_list(request):
    courses = Course.objects.all()
    return render(request, "courses/course_list.html",{"courses":courses})

def add_course(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Course added successfully!")
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'courses/add_course.html', {'form':form})

def view_course(request, id):
    course = Course.objects.get(id=id)
    return render(request, "courses/view_course.html", {"course": course})

def edit_course(request, id):
    course = Course.objects.get(id=id)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "Course updated successfully!")
            return redirect("course_list")
    else:
        form = CourseForm(instance=course)
    return render(request, "courses/edit_course.html", {"form": form})

def delete_course(request, id):
    course = Course.objects.get(id=id)
    course.delete()
    messages.success(request, "Course deleted successfully!")
    return redirect("course_list")

def admin_endrollment(request):
    students = User.objects.filter(role='student')
    courses = Course.objects.all()

    if request.method == "POST":
        student_id = request.POST.get("student")
        course_id = request.POST.get("course")
        
        student = User.objects.get(id=student_id)
        course = Course.objects.get(id=course_id)

       
        enrollment, created = Endrollment.objects.get_or_create(student=student, course=course)
        if created:
            messages.success(request, f"{student.username} enrolled in {course.name} successfully!")
        else:
            messages.warning(request, f"{student.username} is already enrolled in {course.name}.")

        return redirect("admin_endrollment")

    
    endrollments = Endrollment.objects.all()
    for enroll in endrollments:
        video_url = enroll.course.video_url
        if video_url and "watch?v=" in video_url:
            enroll.course.embed_url = video_url.replace("watch?v=", "embed/")
        else:
            enroll.course.embed_url = video_url  

    return render(request, "endrollment/admin_endrollment.html", {
        "students": students,
        "courses": courses,
        "endrollments": endrollments
    })


def student_dashboard(request):
    user = request.user
    
    if not user.is_authenticated or user.role != 'student':
        return redirect('login') 

    
    enrollments = Endrollment.objects.filter(student=user)

    context = {
        "student": user,  # Use user directly
        "enrolled_courses_count": enrollments.count(),
        "completed_videos_count": enrollments.filter(course__video_url__isnull=False).count(),
        "downloaded_pdfs_count": enrollments.filter(course__pdf_file__isnull=False).count(),
        "achievements_count": 0,  # Add logic if you have achievements
    }
    return render(request, "student_panel/student_dashboard.html", context)

def student_profile(request):
    student = request.user  
    
    return render(request, "student_panel/student_profile.html",{
        "student":student
    })

def edit_profile(request):
    student = request.user

    if request.method == "POST":
        student.first_name = request.POST.get("first_name")
        student.last_name = request.POST.get("last_name")
        student.email = request.POST.get("email")
        student.roll_number = request.POST.get("roll_number")
        student.department = request.POST.get("department")
        student.year_of_admission = request.POST.get("year_of_admission")

        student.save()
        messages.success(request, "Profile updated successfully!")
        return redirect("student_profile")

    return render(request, "student_panel/edit_profile.html", {"student": student})

def my_courses(request):
    student = request.user
    enrollments = Endrollment.objects.filter(student=student)

    
    for enroll in enrollments:
        video_url = enroll.course.video_url
        if video_url and "watch?v=" in video_url:
            enroll.course.embed_url = video_url.replace("watch?v=", "embed/")
        else:
            enroll.course.embed_url = video_url 

    return render(request, "student_panel/student_course.html", {
        "enrollments": enrollments
    })



@login_required
def student_courses(request):
    student = request.user
    courses = Course.objects.all()
    enrolled_courses = Endrollment.objects.filter(student=student).values_list('course_id', flat=True)
    return render(request, "student_panel/courses.html", {
        "courses": courses,
        "enrolled_courses": enrolled_courses
    })
    
@login_required
def enroll_in_course(request, course_id):
    student = request.user
    course = get_object_or_404(Course, id=course_id)
    Endrollment.objects.get_or_create(student=student, course=course)
    messages.success(request, f"You are now enrolled in {course.name}")
    return redirect('my-courses')

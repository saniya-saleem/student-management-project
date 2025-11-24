from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    #auth
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    
    #admin panel
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    #student page
    path("student/",views.student_list,name='student'),
    path("students/add/", views.add_student, name="add_student"),
    path("students/<int:id>/view/", views.view_student, name="view_student"),
    path("students/<int:id>/edit/", views.edit_student, name="edit_student"),
    path("students/<int:id>/delete/", views.delete_student, name="delete_student"),
    
    #course page
    path("courses/",views.course_list, name="course_list"),
    path("courses/add/", views.add_course, name="add_course"),
    path("courses/<int:id>/edit/", views.edit_course, name="edit_course"),
    path("courses/<int:id>/delete/", views.delete_course, name="delete_course"),
    path("courses/<int:id>/view/", views.view_course, name="view_course"),
    # endrollment
     path('admin-endrollment/', views.admin_endrollment, name='admin_endrollment'),


    # student_panel
    path('student_dashboard/', views.student_dashboard, name='student_dashboard'),
    path('profile/', views.student_profile, name='student_profile'),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("my-courses/", views.my_courses, name="my-courses"),
    path('student/courses/', views.student_courses, name='student_courses'), 
    path('student/courses/enroll/<int:course_id>/', views.enroll_in_course, name='enroll_in_course'), 
    
]

from django.contrib import admin
from .models import User, Course, Endrollment


admin.site.register(User)
admin.site.register(Course)
admin.site.register(Endrollment)
# Register your models here.

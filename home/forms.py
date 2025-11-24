from django import forms
from django.contrib.auth import get_user_model
from django import forms
from .models import User
from .models import Course


User = get_user_model()

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control', 'placeholder':'Enter password'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control', 'placeholder':'Confirm password'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'role', 'roll_number', 'department', 'year_of_admission', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter username'}),
            'email': forms.EmailInput(attrs={'class':'form-control', 'placeholder':'Enter email'}),
            'role': forms.Select(attrs={'class':'form-select'}),
            'roll_number': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter roll number'}),
            'department': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter department'}),
            'year_of_admission': forms.NumberInput(attrs={'class':'form-control', 'placeholder':'Enter year of admission'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match")
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])  
        if commit:
            user.save()
        return user
    
class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'roll_number', 'department', 'year_of_admission']
        widgets = {
            'username': forms.TextInput(attrs={'class':'form-control'}),
            'email': forms.EmailInput(attrs={'class':'form-control'}),
            'roll_number': forms.TextInput(attrs={'class':'form-control'}),
            'department': forms.TextInput(attrs={'class':'form-control'}),
            'year_of_admission': forms.NumberInput(attrs={'class':'form-control'}),
        }

class StudentForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(), required=False)

    class Meta:
        model = User
        fields = ["username", "email", "roll_number", "department", "password"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

       
        if self.instance and self.instance.pk:
            self.fields.pop("password")
            
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name', 'description', 'image']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Course description'
            }),
            
        }

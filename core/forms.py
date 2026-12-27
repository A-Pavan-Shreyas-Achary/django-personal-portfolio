from django import forms
from .models import Student
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ['name', 'email', 'age', 'course']
    def clean_age(self):
        age = self.cleaned_data['age']

        if age < 18:
            raise forms.ValidationError(
                "Student must be at least 18 years old!"
            )

        return age

class RegisterForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
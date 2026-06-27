from django import forms
from .models import Student, Course


class StudentForm(forms.Form):
    name = forms.CharField(max_length=100)
    age = forms.IntegerField()
    email = forms.EmailField()

    def clean_age(self):
        age = self.cleaned_data['age']

        if age < 18:
            raise forms.ValidationError("სტუდენტი უნდა იყოს სრულწლოვანი")

        return age


class StudentModelForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'email']


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = "__all__"
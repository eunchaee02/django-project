from django import forms
from .models import Student, Teacher


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'first_name',
            'middle_name',
            'last_name',
            'age',
            'course',
            'email',
            'year_level',
            'student_id'
        ]

        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'middle_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'course': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'year_level': forms.NumberInput(attrs={'class': 'form-control'}),
            'student_id': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def clean_first_name(self):
        first_name = self.cleaned_data['first_name'].strip()

        if len(first_name) < 2:
            raise forms.ValidationError(
                "First name must contain at least 2 characters."
            )

        return first_name

    def clean_middle_name(self):
        middle_name = self.cleaned_data['middle_name']

        if middle_name:
            middle_name = middle_name.strip()

            if len(middle_name) < 2:
                raise forms.ValidationError(
                    "Middle name must contain at least 2 characters."
                )

        return middle_name

    def clean_last_name(self):
        last_name = self.cleaned_data['last_name'].strip()

        if len(last_name) < 2:
            raise forms.ValidationError(
                "Last name must contain at least 2 characters."
            )

        return last_name

    def clean_age(self):
        age = self.cleaned_data['age']

        if age < 1 or age > 100:
            raise forms.ValidationError(
                "Age must be between 1 and 100."
            )

        return age

    def clean_year_level(self):
        year_level = self.cleaned_data['year_level']

        if year_level < 1 or year_level > 4:
            raise forms.ValidationError(
                "Year level must be between 1 and 4."
            )

        return year_level


class TeacherForm(forms.ModelForm):

    class Meta:
        model = Teacher

        fields = [
            'teacher_id',
            'first_name',
            'middle_name',
            'last_name',
            'age',
            'email',
            'subject'
        ]

        widgets = {
            'teacher_id': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'middle_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def clean_first_name(self):
        first_name = self.cleaned_data['first_name'].strip()

        if len(first_name) < 2:
            raise forms.ValidationError(
                "First name must contain at least 2 characters."
            )

        return first_name

    def clean_middle_name(self):
        middle_name = self.cleaned_data['middle_name']

        if middle_name:
            middle_name = middle_name.strip()

            if len(middle_name) < 2:
                raise forms.ValidationError(
                    "Middle name must contain at least 2 characters."
                )

        return middle_name

    def clean_last_name(self):
        last_name = self.cleaned_data['last_name'].strip()

        if len(last_name) < 2:
            raise forms.ValidationError(
                "Last name must contain at least 2 characters."
            )

        return last_name

    def clean_age(self):
        age = self.cleaned_data['age']

        if age < 18 or age > 100:
            raise forms.ValidationError(
                "Teacher age must be between 18 and 100."
            )

        return age
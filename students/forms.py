from django import forms
from .models import Students

class StudentForm(forms.ModelForm):
    class Meta:
        model=Students
        fields="__all__"
        
        widgets = {
            "photo": forms.ClearableFileInput(attrs={
                "class": "form-control mb-3  ms-3 me-3 bg-white  py-2.5 "
            }),
            "address":forms.Textarea(attrs={
                "rows":"4 ",
                "class": "block py-2.5  w-full text-sm text-gray-900 bg-white m-3 border-0 border-b-2 border-gray-300 appearance-none focus:outline-none focus:ring-0 focus:border-blue-600 peer",
            }),
            
            "name": forms.TextInput(attrs={
                "class": "block py-2.5  w-full text-sm text-gray-900 bg-white m-3 border-0 border-b-2 border-gray-300 appearance-none focus:outline-none focus:ring-0 focus:border-blue-600 peer",
                "placeholder": " "
            }),

            "email": forms.EmailInput(attrs={
                "class": "block py-2.5  w-full text-sm text-gray-900 bg-white m-3 border-0 border-b-2 border-gray-300 appearance-none focus:outline-none focus:ring-0 focus:border-blue-600 peer",
                "placeholder": " "
            }),

            "age": forms.NumberInput(attrs={
                "class": "block py-2.5  w-full text-sm text-gray-900 bg-white m-3 border-0 border-b-2 border-gray-300 appearance-none focus:outline-none focus:ring-0 focus:border-blue-600 peer",
                "placeholder": " "
            }),

            "course": forms.TextInput(attrs={
                "class": "block py-2.5  w-full text-sm text-gray-900 bg-white m-3 border-0 border-b-2 border-gray-300 appearance-none focus:outline-none focus:ring-0 focus:border-blue-600 peer",
                "placeholder": " "
            }),

            "phone": forms.TextInput(attrs={
                "class": "block py-2.5  w-full text-sm text-gray-900 bg-white m-3 border-0 border-b-2 border-gray-300 appearance-none focus:outline-none focus:ring-0 focus:border-blue-600 peer",
                "placeholder": " "
            }),

        }
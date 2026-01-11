from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','password1','password2']
    
    def __init__(self, *args, **kwargs):
        super(SignupForm, self).__init__(*args, **kwargs)
        
        # Username field
        self.fields['username'].widget.attrs.update({
            'class': 'px-4 py-3 rounded-lg border border-gray-300 focus:border-blue-500 focus:ring-2 focus:ring-blue-200 outline-none transition duration-200',
            'placeholder': 'Enter your username'
        })
        self.fields['username'].help_text = ''
        
        # Password1 field
        self.fields['password1'].widget.attrs.update({
            'class': 'px-4 py-3 rounded-lg border border-gray-300 focus:border-blue-500 focus:ring-2 focus:ring-blue-200 outline-none transition duration-200',
            'placeholder': 'Enter your password'
        })
        
        # Password2 field
        self.fields['password2'].widget.attrs.update({
            'class': 'px-4 py-3 rounded-lg border border-gray-300 focus:border-blue-500 focus:ring-2 focus:ring-blue-200 outline-none transition duration-200',
            'placeholder': 'Confirm your password'
        })
        self.fields['password2'].help_text = ''
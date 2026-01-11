from django import forms
from .models import UserProfile
class Profile_edit_form(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['bio','phone','location','image']



    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
    
        self.fields['bio'].widget.attrs.update({
        'class': 'w-full px-4 py-3 rounded-lg border border-gray-300 focus:border-blue-500 focus:ring-2 focus:ring-blue-200 outline-none transition duration-200',
        'placeholder': 'Tell us about yourself...',
        'rows': '4'
    })
    
        self.fields['phone'].widget.attrs.update({
        'class': 'w-full px-4 py-3 rounded-lg border border-gray-300 focus:border-blue-500 focus:ring-2 focus:ring-blue-200 outline-none transition duration-200',
        'placeholder': 'Enter your phone number'
    })
    
        self.fields['location'].widget.attrs.update({
        'class': 'w-full px-4 py-3 rounded-lg border border-gray-300 focus:border-blue-500 focus:ring-2 focus:ring-blue-200 outline-none transition duration-200',
        'placeholder': 'Enter your address'
    })
        
        self.fields['image'].widget.attrs.update({
    'class': 'block w-full text-sm text-gray-600 file:mr-4 file:py-2 file:px-4 file:rounded-lg file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100 cursor-pointer',
})
        
        self.fields['image'].widget.clear_checkbox_label = ''
        self.fields['image'].widget.initial_text = ''
        self.fields['image'].widget.input_text = ''
        self.fields['image'].widget.template_name = 'django/forms/widgets/file.html'
     
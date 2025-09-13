# from django import forms
# from .models import *

# class Contactfrom(forms.ModelForm):
#     class Meta:
#         model = ContactInfo
#         fields = '__all__'


from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'message']
        
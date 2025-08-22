from django import forms

class ContactForm(forms.Form):
    name=forms.CharField(max_length=100,required=True,label='your name')
    email=forms.EmailField(required=True,label='your email')
    message=forms.CharField(widget=forms.Textarea,required=True,label='your message')
    CHOICES=[
        ('option1','option1'),
        ('option2','option2'),
        ('option3','option3'),
        
    ]
    choice=forms.ChoiceField(choices=CHOICES,required=True,label='Select am option')
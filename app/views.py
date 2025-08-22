from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.core.mail import send_mail
from app.forms import ContactForm
from app.models import Contact

def contact_view(request):
    if request.method== 'POST':
        form= ContactForm(request.POST)
        if form.is_valid():
            contact =Contact(
            name=form.cleaned_data['name'],
            email=form.cleaned_data['email'],
            message=form.cleaned_data['message'],
            choice=form.cleaned_data['choice']
            
        )
        contact.save()
        
        send_mail(
            'new contact form submission',
            f"name:{contact.name}\nEmail:{contact.email}\n Message:{contact.message}\nChoice: {contact.choice}",'chopraishita53@gmail.com',["ishitachopra665@gmail.com"],
            fail_silently=False,
            
        )
        
        return render(request,'success.html',{'name': contact.name})
    else:
        form=ContactForm()
        
    return render(request,'contact.html',{'form':form})
        
        


def home(request):
    return render(request,"home.html")

def about(request):
    return render(request,"about.html")

def project(request):
    return render(request,"project.html")


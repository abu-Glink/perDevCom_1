from django.shortcuts import render, redirect
from main_app.models import *
from .forms import ContactForm

# Create your views here.
def home(request):
    homes = Home.objects.all() 
    portfolio = Portfolio.objects.all() 
    skill = Skill.objects.all() 
    pricing = Pricing.objects.all()



    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ContactForm()

    context = {
        'homes': homes,
        'portfolio': portfolio, 
        'skill': skill, 
        'pricing': pricing,
         'form': form, 
    }
    return render(request, 'home.html', context)




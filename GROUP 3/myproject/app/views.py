from django.shortcuts import render, redirect

# Create your views here.
from django.http import HttpRequest
from django.template import RequestContext
from datetime import datetime

from django.contrib.auth.decorators import login_required

def home(request):
    """Renders the home page."""
    assert isinstance(request, HttpRequest)
    if request.user.is_authenticated:
        return(redirect('/menu'))
    else:
        return render(
            request,
            'app/index.html',
            {
                'title':'Home Page',
                'year': datetime.now().year,
            }
        )

def contact(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/contact.html',
        {
            'title':'Group Member',
            'message1a':'AFIF DZAKIRIN BIN MOHD AZLI (Leader)',
            'message1b':'1201101864',
            'message1c':'+60 11-593 87800',
            'message2a':'RAFIE BIN RAUZAN',
            'message2b':'1201101522',
            'message2c':'+60 14-672 1793',
            'message3a':'MUHAMMAD IRFAN BIN NASIR KHAN',
            'message3b':'1191101753',
            'message3c':'+60 12-670 2591',
            'year':datetime.now().year,
        }
    )

def about(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/about.html',
        {
            'title':'Quotation System',
            'message':'Our software project is about the Quotation System.' 
            'Quotations are usually manually created. For example, usually '
            'people create quotations using microsoft excel and google sheets.'
            'So now we are in modern era, so we need to digitize everything, so '
            'there comes our quotation where is made for digital use for customer '
            'to use everywhere in this world.This quotation system consists of '
            '3 main actors which are Customer, Salesman and Finance Officer ',
            'year':datetime.now().year,
        }
    )

@login_required
def menu(request):

    if (request.user.groups.filter(name='customer').exists()):
        acc_type = "customer"
    if (request.user.groups.filter(name='salesman').exists()):
        acc_type = "salesman"
    if (request.user.groups.filter(name='officer').exists()):
        acc_type = "officer"

    context = {
            'title':'Main Menu',
            'acc_type': acc_type,
            'year':datetime.now().year,
        }
    context['user'] = request.user

    #test test
    print(acc_type)

    return render(request,'app/menu.html',context)



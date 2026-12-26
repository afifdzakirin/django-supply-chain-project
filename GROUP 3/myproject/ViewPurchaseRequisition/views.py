from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from datetime import datetime
from django.http import HttpResponse
from app.models import *
from django.shortcuts import render, get_object_or_404

@login_required
def viewprlist(request):
    all_objects = PurchaseRequisition.objects.all()

    return render(request, 'ViewPR/viewPurchaseRequsitionAll.html', {'all_objects': all_objects})

def CheckPRitem(request):
    if (request.user.groups.filter(name='customer').exists()):
        acc_type = "customer"
    if (request.user.groups.filter(name='salesman').exists()):
        acc_type = "salesman"
    if (request.user.groups.filter(name='officer').exists()):
        acc_type = "officer"

    newrequisitionID = request.POST['requisitionID']

    all_details = PurchaseRequisition.objects.filter(requisitionID=newrequisitionID)
    all_objects = ItemPR.objects.filter(requisitionID=newrequisitionID)

    context = {
        'all_objects': all_objects,
        'all_details': all_details,
        'acc_type': acc_type,
        'requisitionID' :newrequisitionID,
    }
    context['user'] = request.user
    return render(request, 'ViewPR/pritemconfirmation.html', context)

def edititemPR(request):
    newitemID = request.POST['itemID']
    newrequisitionID = request.POST.get['requisitionID']
    newitemQuantity = request.POST['itemQuantity ']

    update = ItemPR.objects.get(itemID=newitemID,requisitionID=newrequisitionID)
    update.itemQuantity = newitemQuantity
    update.save()

    context = {
        'title': 'Verify Delivery Order',
        'year': datetime.now().year,
        'itemID': newrequisitionID,
        'itemQuantity ': newitemQuantity,

    }
    return render(request, 'ViewPR/edititemconfirmation.html', context)

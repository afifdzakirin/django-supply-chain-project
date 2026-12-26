from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from datetime import datetime
from app.models import *

# Create your views here.

@login_required
def PurchaseRequisitionform(request):
    context = {
        'title': 'Create Purchase Requisition Form',
        'year': datetime.now().year,
    }   
    context['user'] = request.user

    return render(request,'createPR/PurchaseRequisitionform.html',context)

def PurchaseRequisitionconfirmation(request):

    newrequisitionID = request.POST['requisitionID']
    newitem = PurchaseRequisition(requisitionID = newrequisitionID,customerName = request.user.username)
    newitem.save()

    context = {

        'title': 'Purchase Requisition Add Item',
        'year': datetime.now().year,
        'requisitionID': newrequisitionID,
    }

    return render(request,'createPR/ItemPRconfirmation.html',context)

def PurchaseRequisitionSave(request):
    newitemID = request.POST['itemID']
    newrequisitionID = request.POST['requisitionID']
    newitemName= request.POST['itemName']
    newitemQuantity = request.POST['itemQuantity']
    purchase_order = PurchaseRequisition.objects.get(pk=newrequisitionID)
    newitem = ItemPR(itemID =newitemID,requisitionID = purchase_order ,itemName = newitemName,itemQuantity = int(newitemQuantity))
    newitem.save()

    context = {

        'title': 'Purchase Requisition Add Item',
        'year': datetime.now().year,
        'requisitionID': newrequisitionID,
    }
    return render(request,'createPR/ItemPRconfirmation.html',context)

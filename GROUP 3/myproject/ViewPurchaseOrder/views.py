from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from datetime import datetime
from app.models import PurchaseOrder,ItemOrder


@login_required
def PurchaseOrderSave(request):
    all_objects = PurchaseOrder.objects.all()

    return render(request, 'ViewPurchaseOrder/ViewPurchaseOrderAll.html', {'all_objects': all_objects})

def CheckItemOrder(request):
    neworderID = request.POST['orderID']
    
    all_objects = ItemOrder.objects.filter(orderID=neworderID)
    all_details = PurchaseOrder.objects.filter(orderID=neworderID)

    context = {
        'all_objects': all_objects,
        'all_details': all_details,
    }
    return render(request, 'ViewPurchaseOrder/ItemOrderconfirmation.html', context)
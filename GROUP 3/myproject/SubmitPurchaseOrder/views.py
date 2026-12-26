from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from datetime import datetime
from app.models import PurchaseOrder,ItemOrder

# Create your views here.

@login_required
def PurchaseOrderform(request):
    context = {
        'title': 'Submit Purchase Order Form',
        'year': datetime.now().year,
    }
    context['user'] = request.user

    return render(request,'SubmitPurchaseOrder/PurchaseOrderform.html',context)

def PurchaseOrderconfirmation(request):

    neworderID = request.POST['orderID']
    newsalesman_name= request.POST['salesman_name']
    newCustomerName= request.POST['CustomerName']
    neworder_status= request.POST['order_status']

    newitem = PurchaseOrder(orderID = neworderID, officer_name = request.user.username, salesman_name =
        newsalesman_name,CustomerName= newCustomerName,order_status = neworder_status)
    newitem.save()

    context = {

        'title': 'Purchase Order Add Item',
        'year': datetime.now().year,
        'orderID': neworderID,
    }
    print(neworderID)
    print(type(neworderID))
    return render(request,'SubmitPurchaseOrder/ItemOrderconfirmation.html',context)

def PurchaseOrderSave(request):
    newitemID = request.POST['itemID']
    neworderID = request.POST['orderID']
    purchase_order = PurchaseOrder.objects.get(pk=neworderID)
    newitemName= request.POST['itemName']
    newitemQuantity = request.POST['itemQuantity']
    newitemPrice = request.POST['itemPrice']

    print(purchase_order)
    print(type(purchase_order))

    newitem = ItemOrder(itemID =newitemID,orderID = purchase_order,itemName=newitemName,itemQuantity=
    int(newitemQuantity),itemPrice=float(newitemPrice))
    newitem.save()

    context = {

        'title': 'Purchase Order Add Item',
        'year': datetime.now().year,
        'orderID': neworderID,
    }
    return render(request,'SubmitPurchaseOrder/ItemOrderconfirmation.html',context)
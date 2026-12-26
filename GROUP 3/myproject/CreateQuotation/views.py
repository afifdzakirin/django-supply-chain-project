from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from datetime import datetime
from app.models import Quotation,ItemQuotation

@login_required
def addquotationform(request):
    context = {
    'title': 'Add Quotation Form',
    'year': datetime.now().year,
    }
    context['user'] = request.user
    return render(request,'CreateQuotation/addquotationform.html',context)

def addquotationconfirmation(request):
    newquotationID = request.POST['quotationID']
    newquotationDate = request.POST['quotationDate']
    newrequisitionID = request.POST['requisitionID']
    newcustomerName = request.POST['CustomerName']

    newquotation = Quotation(quotationID = newquotationID, quotationDate = newquotationDate, requisitionID = newrequisitionID, CustomerName = newcustomerName)
    newquotation.save()

    context = {
        'title': 'Quotation Add Item',
        'year': datetime.now().year,
        'quotationID': newquotationID,
    }
    return render(request,'CreateQuotation/addquotationconfirmation.html',context)

def QuotationSave(request):
    newquotationID = request.POST['quotationID']
    quotationed = Quotation.objects.get(pk=newquotationID)
    newitemID = request.POST['itemID']
    newitemName = request.POST['itemName']
    newitemQuantity = request.POST['itemQuantity']
    newitemPrice = request.POST['itemPrice']
    newtotalPrice = request.POST['totalPrice']

    newitem = ItemQuotation(quotationID = quotationed, itemID = newitemID, itemName = newitemName, itemQuantity = int(newitemQuantity),itemPrice = int(newitemPrice) ,totalPrice = int(newtotalPrice))
    newitem.save()

    context = {
        'title': 'Quotation Add Item',
        'year': datetime.now().year,
        'quotationID': newquotationID,
    }
    return render(request,'CreateQuotation/addquotationconfirmation.html',context)



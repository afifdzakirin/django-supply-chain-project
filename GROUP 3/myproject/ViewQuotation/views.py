from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from datetime import datetime
from app.models import Quotation,ItemQuotation


@login_required
def ViewQuotation(request):
    all_objects = Quotation.objects.all()
    return render(request, 'ViewQuotation/ViewQuotationAll.html', {'all_objects': all_objects})

def CheckItemQuotation(request):
    newquotationID = request.POST['quotationID']
    all_objects = ItemQuotation.objects.filter(quotationID=newquotationID)
    all_details = Quotation.objects.filter(quotationID=newquotationID)

    context = {
        'all_objects': all_objects,
        'all_details': all_details,
    }
    return render(request, 'ViewQuotation/ItemQuotationconfirmation.html', context)
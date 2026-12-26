from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from datetime import datetime
from app.models import PurchaseOrder, ItemOrder

@login_required
def generate_report(request):
    all_objects = PurchaseOrder.objects.all()

    
    return render(request, 'GenerateReport/report.html', { 
    'all_objects': all_objects})


def generate_report_2(request):
    neworderID = request.POST['orderID']
    
    all_objects = ItemOrder.objects.filter(orderID=neworderID)
    all_details = PurchaseOrder.objects.filter(orderID=neworderID)

    context = {
        'all_objects': all_objects,
        'all_details': all_details,
        'report_date': datetime.now(),
        'user': request.user.first_name
    }
    return render(request, 'GenerateReport/ItemOrderconfirmation.html', context)

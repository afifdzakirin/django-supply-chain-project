"""myproject URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, re_path
from app import views as main_views
import django.contrib.auth.views
from django.contrib.auth.views import LoginView, LogoutView
from datetime import datetime

from additem import views as additem_views
from SubmitPurchaseOrder import views as SubmitPurchaseOrder_views
from CreateQuotation import views as CreateQuotation_views
from ViewQuotation import views as ViewQuotation_views
from ViewPurchaseOrder import views as ViewPurchaseOrder_views
from GenerateReport import views as GenerateReport_views
from ViewPurchaseRequisition import views as ViewPurchaseRequisition_views
from CreatePurchaseRequisition import views as CreatePurchaseRequisition_views
from ViewPurchaseRequisition import views as ViewPurchaseRequisition_views

admin.autodiscover()

urlpatterns = [
    path('admin/', admin.site.urls),
    re_path(r'^$', main_views.home, name='home'),
    re_path(r'^contact$', main_views.contact, name='contact'),
    re_path(r'^about$', main_views.about, name='about'),
    re_path(r'^login/$',
        LoginView.as_view(template_name = 'app/login.html'),
        name='login'),
    re_path(r'^logout$',
        LogoutView.as_view(template_name = 'app/index.html'),
        name='logout'),
    re_path(r'^menu$', main_views.menu, name='menu'),

    re_path(r'^additemform$', additem_views.additemform, name='additem_form'),
    re_path(r'^additemconfirmation$', additem_views.additemconfirmation, name='additem_confirmation'),

    re_path(r'^PurchaseOrderform$', 
        SubmitPurchaseOrder_views.PurchaseOrderform, name='SubmitPurchaseOrder_form'),
    re_path(r'^PurchaseOrderconfirmation$', 
        SubmitPurchaseOrder_views.PurchaseOrderconfirmation, name='SubmitPurchaseOrder_confirmation'),
    re_path(r'^PurchaseOrderSave$', 
        SubmitPurchaseOrder_views.PurchaseOrderSave, name='SubmitPurchaseOrder_confirmation'),
    re_path(r'^ViewPurchaseOrderAll$', 
        ViewPurchaseOrder_views.PurchaseOrderSave, name='PurchaseOrderSave_page'),
    re_path(r'^CheckPRitem',ViewPurchaseRequisition_views.CheckPRitem, name='CheckPRitem_page'), 

    re_path(r'^addquotationform$', 
        CreateQuotation_views.addquotationform, name='SubmitPurchaseOrder_form'),
    re_path(r'^addquotationconfirmation$', 
        CreateQuotation_views.addquotationconfirmation, name='SubmitPurchaseOrder_confirmation'),
    re_path(r'^QuotationSave$', 
        CreateQuotation_views.QuotationSave, name='Quotation_Save'),
    re_path(r'^ViewQuotationAll$', 
        ViewQuotation_views.ViewQuotation, name='View_QuotationAll'),
    re_path(r'^CheckItemQuotation$', 
        ViewQuotation_views.CheckItemQuotation, name='Check_ItemQuotation'),

    re_path(r'^PurchaseRequisitionform$', 
        CreatePurchaseRequisition_views.PurchaseRequisitionform, name='CreatePurchaseRequisition_form'),
    re_path(r'^PurchaseRequisitionconfirmation$', 
        CreatePurchaseRequisition_views.PurchaseRequisitionconfirmation, name='CreatePurchaseRequisition_confirmation'),
    re_path(r'^PurchaseRequisitionSave$', 
        CreatePurchaseRequisition_views.PurchaseRequisitionSave, name='CreatePurchaseRequisition_confirmation'),
    re_path(r'^viewPurchaseRequisitionAll',ViewPurchaseRequisition_views.viewprlist, name='viewprlist_page'),
    
    re_path(r'^edititemconfirmation$',ViewPurchaseRequisition_views.edititemPR, name='edititemconfirmation'),

    re_path(r'^CheckItemOrder$', 
        ViewPurchaseOrder_views.CheckItemOrder, name='CheckItemOrder_page'),
    re_path(r'^generate_report$', 
        GenerateReport_views.generate_report, name='generate_report_page'),
    re_path(r'^generate_report_2$', 
        GenerateReport_views.generate_report_2, name='generate_report_2page'),
        
]

from django.contrib import admin
from app.models import *


admin.site.register(Item)

admin.site.register(PurchaseOrder)
admin.site.register(ItemOrder)

admin.site.register(Quotation)
admin.site.register(ItemQuotation)

admin.site.register(PurchaseRequisition)
admin.site.register(ItemPR)


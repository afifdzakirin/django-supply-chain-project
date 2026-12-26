"""
Definition of models.
"""

from django.db import models

from django.contrib.auth.models import User


class Item(models.Model):
    item_id = models.CharField(primary_key=True, max_length=10)
    item_name = models.TextField()
    item_description = models.TextField(null=True,default=None, blank=True)
    def __str__(self):
        return str(self.item_id)

#sharing entity
class PurchaseOrder(models.Model):
    orderID = models.CharField(primary_key=True, max_length=10)
    officer_name = models.TextField()
    salesman_name = models.TextField()
    CustomerName= models.TextField()
    order_status = models.TextField()
    def __str__(self):
        return str(self.orderID)

class ItemOrder(models.Model):
    itemID = models.CharField(primary_key=True, max_length=10)
    orderID = models.ForeignKey(PurchaseOrder, on_delete = models.CASCADE,
    default=None)
    itemName = models.CharField(max_length=20)
    itemQuantity = models.IntegerField()
    itemPrice = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return str(self.itemID)

class Quotation(models.Model):
    quotationID = models.CharField(primary_key=True, max_length=10)
    quotationDate= models.DateField()
    requisitionID = models.CharField(max_length=10)
    CustomerName= models.TextField()
    def __str__(self):
        return str(self.quotationID)

class ItemQuotation(models.Model):
    quotationID = models.ForeignKey(Quotation, on_delete = models.CASCADE,default=None)
    itemID = models.CharField(primary_key=True, max_length=10)
    itemName = models.CharField(max_length=20)
    itemQuantity = models.IntegerField()
    itemPrice = models.DecimalField(max_digits=10, decimal_places=2)
    totalPrice = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return str(self.itemID)

class PurchaseRequisition(models.Model):
    requisitionID = models.CharField(primary_key=True, max_length=10)
    customerName = models.TextField()
    def __str__(self):  
        return str(self.requisitionID)
    
class ItemPR(models.Model):
    itemID = models.CharField(primary_key=True, max_length=10)
    requisitionID = models.ForeignKey(PurchaseRequisition, on_delete = models.CASCADE,default=None)
    itemName = models.CharField(max_length=20)
    itemQuantity = models.IntegerField()
    def __str__(self):
        return str(self.itemID)
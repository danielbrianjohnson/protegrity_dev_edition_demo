from django.db import models
from django.contrib.auth.models import User


class InventoryItem(models.Model):
    # Basic inventory fields
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    sku = models.CharField(max_length=50, unique=True)
    quantity = models.IntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Sensitive fields for data masking testing
    entered_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inventory_entries')
    supplier_contact_email = models.EmailField()
    supplier_phone = models.CharField(max_length=20)
    internal_notes = models.TextField(help_text="Internal sensitive notes")
    cost_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Sensitive cost information")
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} ({self.sku})"

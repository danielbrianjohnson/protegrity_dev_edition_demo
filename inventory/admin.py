from django.contrib import admin
from .models import InventoryItem


@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = [
        'name', 'sku', 'quantity', 'price', 'cost_price', 
        'entered_by', 'supplier_contact_email', 'created_at'
    ]
    list_filter = ['entered_by', 'created_at']
    search_fields = ['name', 'sku', 'supplier_contact_email']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'sku', 'quantity', 'price')
        }),
        ('Sensitive Information', {
            'fields': ('cost_price', 'supplier_contact_email', 'supplier_phone', 'internal_notes'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('entered_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

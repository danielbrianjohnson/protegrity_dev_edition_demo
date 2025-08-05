from rest_framework import serializers
from django.contrib.auth.models import User
from .models import InventoryItem


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']


class InventoryItemSerializer(serializers.ModelSerializer):
    entered_by = UserSerializer(read_only=True)
    
    class Meta:
        model = InventoryItem
        fields = [
            'id',
            'name',
            'description',
            'sku',
            'quantity',
            'price',
            'entered_by',
            'supplier_contact_email',
            'supplier_phone',
            'internal_notes',
            'cost_price',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

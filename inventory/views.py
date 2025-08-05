from rest_framework import generics, status
from rest_framework.response import Response
from .models import InventoryItem
from .serializers import InventoryItemSerializer
import protegrity_developer_python


class InventoryItemListCreateView(generics.ListCreateAPIView):
    queryset = InventoryItem.objects.all()
    serializer_class = InventoryItemSerializer
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Configure protegrity once during initialization
        # protegrity_developer_python.configure(
        #     endpoint_url="http://localhost:8580/pty/data-discovery/v1.0/classify",
        #     named_entity_map={"EMAIL_ADDRESS": "EMAIL", "SOCIAL_SECURITY_NUMBER": "SSN"},
        #     masking_char="#",
        #     classification_score_threshold=0.6,
        #     method="redact",
        #     enable_logging=True,
        #     log_level="info"
        # )
    
    def get_queryset(self):
        """Override to apply masking to the queryset"""
        queryset = InventoryItem.objects.all()
        return queryset
        # return self._apply_masking(queryset)
    
    # def _apply_masking(self, queryset):
    #     """Apply protegrity masking to sensitive fields"""
    #     for item in queryset:
    #         # Mask user email
    #         if item.entered_by and item.entered_by.email:
    #             original_email = item.entered_by.email
    #             masked_email = protegrity_developer_python.find_and_redact(original_email)
    #             item.entered_by.email = masked_email
    #             print(f"Masked user email: {original_email} -> {masked_email}")
            
    #         # Mask supplier contact email
    #         if item.supplier_contact_email:
    #             original_supplier_email = item.supplier_contact_email
    #             masked_supplier_email = protegrity_developer_python.find_and_redact(original_supplier_email)
    #             item.supplier_contact_email = masked_supplier_email
    #             print(f"Masked supplier email: {original_supplier_email} -> {masked_supplier_email}")
            
    #         # Mask supplier phone
    #         if item.supplier_phone:
    #             original_phone = item.supplier_phone
    #             masked_phone = protegrity_developer_python.find_and_redact(original_phone)
    #             item.supplier_phone = masked_phone
    #             print(f"Masked supplier phone: {original_phone} -> {masked_phone}")
            
    #         # Mask internal notes
    #         if item.internal_notes:
    #             original_notes = item.internal_notes
    #             masked_notes = protegrity_developer_python.find_and_redact(original_notes)
    #             item.internal_notes = masked_notes
    #             print(f"Masked internal notes: {original_notes} -> {masked_notes}")

    #         # add masking for first and last names
    #         if item.entered_by.first_name:
    #             original_first_name = item.entered_by.first_name
    #             masked_first_name = protegrity_developer_python.find_and_redact(original_first_name)
    #             item.entered_by.first_name = masked_first_name
    #             print(f"Masked first name: {original_first_name} -> {masked_first_name}")
    #         if item.entered_by.last_name:
    #             original_last_name = item.entered_by.last_name
    #             masked_last_name = protegrity_developer_python.find_and_redact(original_last_name)
    #             item.entered_by.last_name = masked_last_name
    #             print(f"Masked last name: {original_last_name} -> {masked_last_name}")
            
    #         #add maksing for username
    #         if item.entered_by.username:
    #             original_username = item.entered_by.username
    #             masked_username = protegrity_developer_python.find_and_redact(original_username)
    #             item.entered_by.username = masked_username
    #             print(f"Masked username: {original_username} -> {masked_username}")
        
    #     return queryset
    
    def perform_create(self, serializer):
        # For testing purposes, we'll use the first user if no authentication
        from django.contrib.auth.models import User
        user = User.objects.first()
        if user:
            serializer.save(entered_by=user)
        else:
            serializer.save()


class InventoryItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InventoryItem.objects.all()
    serializer_class = InventoryItemSerializer
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Configure protegrity once during initialization
        protegrity_developer_python.configure(
            endpoint_url="http://localhost:8580/pty/data-discovery/v1.0/classify",
            named_entity_map={
                "EMAIL_ADDRESS": "EMAIL",
                "first_name": "FIRST_NAME",
                "last_name": "LAST_NAME",
            },
            masking_char="#",
            classification_score_threshold=0.6,
            method="redact",
            enable_logging=True,
            log_level="info"
        )
    
    def get_object(self):
        """Override to apply masking to the single object"""
        obj = super().get_object()
        return obj
        # return self._apply_masking_to_object(obj)
    
    # def _apply_masking_to_object(self, obj):
    #     """Apply protegrity masking to sensitive fields of a single object"""
    #     # Mask user email
    #     if obj.entered_by and obj.entered_by.email:
    #         original_email = obj.entered_by.email
    #         masked_email = protegrity_developer_python.find_and_redact(original_email)
    #         obj.entered_by.email = masked_email
    #         print(f"Masked user email: {original_email} -> {masked_email}")
        
    #     # Mask supplier contact email
    #     if obj.supplier_contact_email:
    #         original_supplier_email = obj.supplier_contact_email
    #         masked_supplier_email = protegrity_developer_python.find_and_redact(original_supplier_email)
    #         obj.supplier_contact_email = masked_supplier_email
    #         print(f"Masked supplier email: {original_supplier_email} -> {masked_supplier_email}")
        
    #     # Mask supplier phone
    #     if obj.supplier_phone:
    #         original_phone = obj.supplier_phone
    #         masked_phone = protegrity_developer_python.find_and_redact(original_phone)
    #         obj.supplier_phone = masked_phone
    #         print(f"Masked supplier phone: {original_phone} -> {masked_phone}")
        
    #     # Mask internal notes
    #     if obj.internal_notes:
    #         original_notes = obj.internal_notes
    #         masked_notes = protegrity_developer_python.find_and_redact(original_notes)
    #         obj.internal_notes = masked_notes
    #         print(f"Masked internal notes: {original_notes} -> {masked_notes}")
        
    #     return obj

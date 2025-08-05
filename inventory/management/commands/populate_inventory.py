from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from inventory.models import InventoryItem
from decimal import Decimal


class Command(BaseCommand):
    help = 'Populate the database with sample inventory data'

    def handle(self, *args, **options):
        # Create test users if they don't exist
        users_data = [
            {'username': 'john_doe', 'email': 'john.doe@company.com', 'first_name': 'John', 'last_name': 'Doe'},
            {'username': 'jane_smith', 'email': 'jane.smith@company.com', 'first_name': 'Jane', 'last_name': 'Smith'},
            {'username': 'mike_wilson', 'email': 'mike.wilson@company.com', 'first_name': 'Mike', 'last_name': 'Wilson'},
        ]
        
        users = []
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults=user_data
            )
            users.append(user)
            if created:
                self.stdout.write(f'Created user: {user.username}')

        # Sample inventory data with sensitive information
        inventory_data = [
            {
                'name': 'Wireless Bluetooth Headphones',
                'description': 'Premium noise-canceling wireless headphones',
                'sku': 'WBH-001',
                'quantity': 45,
                'price': Decimal('199.99'),
                'cost_price': Decimal('89.50'),
                'supplier_contact_email': 'supplier1@audiotech.com',
                'supplier_phone': '+1-555-0123',
                'internal_notes': 'High margin item. Supplier offers 15% discount on orders >100 units. Contact Sarah for bulk pricing.',
                'entered_by': users[0]
            },
            {
                'name': 'Gaming Mechanical Keyboard',
                'description': 'RGB backlit mechanical keyboard with Cherry MX switches',
                'sku': 'GMK-002',
                'quantity': 23,
                'price': Decimal('149.99'),
                'cost_price': Decimal('67.25'),
                'supplier_contact_email': 'orders@gamingtech.com',
                'supplier_phone': '+1-555-0456',
                'internal_notes': 'Popular item during holiday season. Supplier has quality issues with blue switches - avoid.',
                'entered_by': users[1]
            },
            {
                'name': 'Smartphone Case - iPhone 15',
                'description': 'Protective case with wireless charging compatibility',
                'sku': 'SPC-003',
                'quantity': 156,
                'price': Decimal('29.99'),
                'cost_price': Decimal('8.75'),
                'supplier_contact_email': 'support@mobilecases.com',
                'supplier_phone': '+1-555-0789',
                'internal_notes': 'Excellent profit margin. Supplier payment terms: Net 30. Contact Lisa for expedited shipping.',
                'entered_by': users[2]
            },
            {
                'name': 'USB-C Hub with HDMI',
                'description': '7-in-1 USB-C hub with 4K HDMI output',
                'sku': 'UCH-004',
                'quantity': 78,
                'price': Decimal('79.99'),
                'cost_price': Decimal('32.40'),
                'supplier_contact_email': 'wholesale@connecthub.com',
                'supplier_phone': '+1-555-0321',
                'internal_notes': 'Customer complaints about overheating. Consider switching suppliers. Current supplier owes us $2,500 credit.',
                'entered_by': users[0]
            },
            {
                'name': 'Wireless Charging Pad',
                'description': 'Fast wireless charging pad for Qi-enabled devices',
                'sku': 'WCP-005',
                'quantity': 92,
                'price': Decimal('39.99'),
                'cost_price': Decimal('14.20'),
                'supplier_contact_email': 'sales@powertech.com',
                'supplier_phone': '+1-555-0654',
                'internal_notes': 'Reliable supplier. CEO John Smith personal contact: john.smith@powertech.com. VIP customer discount available.',
                'entered_by': users[1]
            }
        ]

        # Create inventory items
        for item_data in inventory_data:
            item, created = InventoryItem.objects.get_or_create(
                sku=item_data['sku'],
                defaults=item_data
            )
            if created:
                self.stdout.write(f'Created inventory item: {item.name} ({item.sku})')
            else:
                self.stdout.write(f'Item already exists: {item.name} ({item.sku})')

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully populated database with {len(inventory_data)} inventory items and {len(users)} users'
            )
        )

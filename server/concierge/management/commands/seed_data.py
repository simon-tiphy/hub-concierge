from django.core.management.base import BaseCommand
from concierge.models import Shop
from concierge.data import SHOPS

class Command(BaseCommand):
    help = 'Seeds the database with initial shop data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')
        
        # Clear existing data
        Shop.objects.all().delete()
        
        for shop_data in SHOPS:
            # Generate a Google Maps link (simplified)
            query = f"{shop_data['name']} The Hub Karen".replace(" ", "+")
            map_url = f"https://www.google.com/maps/search/?api=1&query={query}"
            
            Shop.objects.create(
                name=shop_data['name'],
                category=shop_data['category'],
                location=shop_data['location'],
                description=shop_data['description'],
                keywords=",".join(shop_data['keywords']),
                map_url=map_url
            )
            
        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {len(SHOPS)} shops'))

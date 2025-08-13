import json
import os
from django.core.management.base import BaseCommand
from store.models import Product

class Command(BaseCommand):
    help = 'Seed products from JSON file'

    def add_arguments(self, parser):
        parser.add_argument('--file', type=str, default='products.json')

    def handle(self, *args, **options):
        path = options['file']
        if not os.path.exists(path):
            self.stdout.write(self.style.ERROR(f'File not found: {path}'))
            return
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for obj in data:
            p, created = Product.objects.get_or_create(
                title=obj.get('title'),
                defaults={
                    'price': obj.get('price', 0.0),
                    'description': obj.get('description', ''),
                    'category': obj.get('category', ''),
                    'image_url': obj.get('image_url', ''),
                    'sold': obj.get('sold', False),
                    'is_sale': obj.get('is_sale', False),
                }
            )
            if not created:
                p.price = obj.get('price', p.price)
                p.description = obj.get('description', p.description)
                p.category = obj.get('category', p.category)
                p.image_url = obj.get('image_url', p.image_url)
                p.sold = obj.get('sold', p.sold)
                p.is_sale = obj.get('is_sale', p.is_sale)
                p.save()
        self.stdout.write(self.style.SUCCESS('Products seeded successfully'))

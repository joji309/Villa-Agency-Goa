import os
import shutil
from django.core.management.base import BaseCommand
from django.conf import settings
from core.models import Property

class Command(BaseCommand):
    help = "Seeds original property data and copies static images into media folder"

    def handle(self, *args, **options):
        self.stdout.write("Starting database seeding...")

        # 1. Create Media Directory
        media_properties_dir = os.path.join(settings.MEDIA_ROOT, 'properties')
        os.makedirs(media_properties_dir, exist_ok=True)
        self.stdout.write(f"Created media directory at: {media_properties_dir}")

        # 2. Map of source images to copy to media
        static_img_dir = os.path.join(settings.BASE_DIR, 'static', 'assets', 'images')
        images_to_copy = [
            'property-01.jpg',
            'property-02.jpg',
            'property-03.jpg',
            'property-04.jpg',
            'property-05.jpg',
            'property-06.jpg',
            'deal-01.jpg',
            'deal-02.jpg',
            'deal-03.jpg',
            'single-property.jpg',
            'featured.jpg'
        ]

        for img_name in images_to_copy:
            src_path = os.path.join(static_img_dir, img_name)
            dest_path = os.path.join(media_properties_dir, img_name)
            if os.path.exists(src_path):
                shutil.copy2(src_path, dest_path)
                self.stdout.write(f"Copied {img_name} to media folder.")
            else:
                self.stdout.write(self.style.WARNING(f"Static image not found: {src_path}"))

        # 3. Seed Properties
        properties_data = [
            # Banner + Listing Properties
            {
                'title': '18 New Street Miami, OR 97219',
                'category': 'villa',
                'category_display': 'Luxury Villa',
                'price': 2264000.00,
                'bedrooms': 8,
                'bathrooms': 8,
                'area_sqm': 545,
                'floor': '3',
                'parking': '6 spots',
                'payment_process': 'Bank',
                'image': 'properties/property-01.jpg',
                'description': 'This spectacular luxury villa is located in the most exclusive neighborhood of Miami. Boasting 8 spacious bedrooms and 8 modern bathrooms, it features premium sea views, a magnificent private pool, and automated home systems throughout. Perfectly situated for convenience and elite living.',
                'show_in_banner': True,
                'banner_title': 'Hurry!\nGet the Best Villa for you',
                'banner_subtitle': 'Toronto, Canada',
                'is_featured': True,
                'is_best_deal': False
            },
            {
                'title': '54 Mid Street Florida, OR 27001',
                'category': 'villa',
                'category_display': 'Luxury Villa',
                'price': 1180000.00,
                'bedrooms': 6,
                'bathrooms': 5,
                'area_sqm': 450,
                'floor': '3',
                'parking': '8 spots',
                'payment_process': 'Bank',
                'image': 'properties/property-02.jpg',
                'description': 'Enjoy the premium lifestyle of Florida in this custom-built luxury villa. Offering wide balconies, an open floor plan, 6 beautiful bedrooms, 5 bathrooms, and extensive private garage parking. Close to top-tier schools and beach facilities.',
                'show_in_banner': True,
                'banner_title': 'Be Quick!\nGet the best villa in town',
                'banner_subtitle': 'Melbourne, Australia',
                'is_featured': False,
                'is_best_deal': False
            },
            {
                'title': '26 Old Street Miami, OR 38540',
                'category': 'villa',
                'category_display': 'Luxury Villa',
                'price': 1460000.00,
                'bedrooms': 5,
                'bathrooms': 4,
                'area_sqm': 225,
                'floor': '3',
                'parking': '10 spots',
                'payment_process': 'Bank',
                'image': 'properties/property-03.jpg',
                'description': 'Classic elegance meets contemporary luxury. This Miami villa has 5 grand bedrooms, 4 bathrooms, high ceilings, custom-fitted kitchen, and lush outdoor gardens. Ready for immediate occupancy with contract-ready clearance.',
                'show_in_banner': True,
                'banner_title': 'Act Now!\nGet the highest level penthouse',
                'banner_subtitle': 'Miami, South Florida',
                'is_featured': False,
                'is_best_deal': False
            },
            {
                'title': '12 New Street Miami, OR 12650',
                'category': 'apartment',
                'category_display': 'Apartment',
                'price': 584500.00,
                'bedrooms': 4,
                'bathrooms': 3,
                'area_sqm': 125,
                'floor': '25th',
                'parking': '2 cars',
                'payment_process': 'Bank',
                'image': 'properties/property-04.jpg',
                'description': 'A stunning modern high-rise apartment offering breathtaking city skyline views. This spacious 4-bedroom, 3-bathroom apartment includes 24/7 security, gym access, secure parking, and sits right in the heart of downtown Miami.',
                'show_in_banner': False,
                'is_featured': False,
                'is_best_deal': False
            },
            {
                'title': '34 Beach Street Miami, OR 42680',
                'category': 'penthouse',
                'category_display': 'Penthouse',
                'price': 925600.00,
                'bedrooms': 4,
                'bathrooms': 4,
                'area_sqm': 180,
                'floor': '38th',
                'parking': '2 cars',
                'payment_process': 'Bank',
                'image': 'properties/property-05.jpg',
                'description': 'Stunning penthouse on the 38th floor of the Beachside Towers. Features 360-degree panoramic ocean views, private elevator access, custom finishes, 4 bedrooms, 4 bathrooms, and state-of-the-art security.',
                'show_in_banner': False,
                'is_featured': False,
                'is_best_deal': False
            },
            {
                'title': '22 New Street Portland, OR 16540',
                'category': 'condo',
                'category_display': 'Modern Condo',
                'price': 450000.00,
                'bedrooms': 3,
                'bathrooms': 2,
                'area_sqm': 165,
                'floor': '26th',
                'parking': '3 cars',
                'payment_process': 'Bank',
                'image': 'properties/property-06.jpg',
                'description': 'Sleek, minimalist modern condo located in Portland’s booming district. Offers floor-to-ceiling glass windows, 3 bedrooms, 2 bathrooms, low HOA fees, and secure parking for 3 cars. Excellent entry-level luxury property.',
                'show_in_banner': False,
                'is_featured': False,
                'is_best_deal': False
            },

            # Additional properties for full list page (including Isotope filtering / pagination testing)
            {
                'title': '14 Mid Street Miami, OR 36450',
                'category': 'villa',
                'category_display': 'Luxury Villa',
                'price': 980000.00,
                'bedrooms': 8,
                'bathrooms': 8,
                'area_sqm': 550,
                'floor': '3',
                'parking': '12 spots',
                'payment_process': 'Bank',
                'image': 'properties/property-03.jpg',
                'description': 'Expansive estate villa with 8 bedrooms, 8 bathrooms, large dining hall, swimming pool, and gated parking. A prime opportunity for luxury guest hosting or multi-generational families.',
                'show_in_banner': False,
                'is_featured': False,
                'is_best_deal': False
            },
            {
                'title': '26 Old Street Miami, OR 12870',
                'category': 'villa',
                'category_display': 'Luxury Villa',
                'price': 1520000.00,
                'bedrooms': 12,
                'bathrooms': 15,
                'area_sqm': 380,
                'floor': '3',
                'parking': '14 spots',
                'payment_process': 'Bank',
                'image': 'properties/property-02.jpg',
                'description': 'An architectural marvel. This massive villa features 12 bedrooms, 15 bathrooms, private theater, wine cellar, and private spa. Ready for the most demanding buyers.',
                'show_in_banner': False,
                'is_featured': False,
                'is_best_deal': False
            },
            {
                'title': '34 New Street Miami, OR 24650',
                'category': 'villa',
                'category_display': 'Luxury Villa',
                'price': 3145000.00,
                'bedrooms': 10,
                'bathrooms': 12,
                'area_sqm': 860,
                'floor': '3',
                'parking': '10 spots',
                'payment_process': 'Bank',
                'image': 'properties/property-01.jpg',
                'description': 'Ultra-luxury seafront compound in Miami. 10 bedrooms, 12 bathrooms, fully furnished with high-end designer labels, infinite edge pool, and private boat dock.',
                'show_in_banner': False,
                'is_featured': False,
                'is_best_deal': False
            },

            # Best Deals Properties (Specifically mapped to Deal 1, 2, 3)
            {
                'title': 'Premium Plaza Apartment Deal',
                'category': 'apartment',
                'category_display': 'Apartment',
                'price': 485000.00,
                'bedrooms': 4,
                'bathrooms': 3,
                'area_sqm': 185,
                'floor': '26th',
                'parking': 'Yes',
                'payment_process': 'Bank',
                'image': 'properties/deal-01.jpg',
                'description': 'A premium best deal apartment on the 26th floor. Exceptional spacing, complete security, fully ready contract, and flexible bank financing. Get the best of urban living today.',
                'show_in_banner': False,
                'is_featured': False,
                'is_best_deal': True
            },
            {
                'title': 'Classic Villa Best Deal',
                'category': 'villa',
                'category_display': 'Villa House',
                'price': 950000.00,
                'bedrooms': 5,
                'bathrooms': 4,
                'area_sqm': 250,
                'floor': '26th',
                'parking': 'Yes',
                'payment_process': 'Bank',
                'image': 'properties/deal-02.jpg',
                'description': 'Exclusive family villa on the hills with 5 bed rooms and a grand hall. Perfect neighborhood, 24/7 control, payment ready via easy banker financing. Fully landscaped garden included.',
                'show_in_banner': False,
                'is_featured': False,
                'is_best_deal': True
            },
            {
                'title': 'Skyline Penthouse Best Deal',
                'category': 'penthouse',
                'category_display': 'Penthouse',
                'price': 1250000.00,
                'bedrooms': 6,
                'bathrooms': 5,
                'area_sqm': 320,
                'floor': '34th',
                'parking': 'Yes',
                'payment_process': 'Bank',
                'image': 'properties/deal-03.jpg',
                'description': 'The absolute ultimate skyline penthouse deal. Sweeping city panoramas, 6 palatial bedrooms, bespoke marble bathrooms, private helipad rights, and premium bank clearance.',
                'show_in_banner': False,
                'is_featured': False,
                'is_best_deal': True
            },

            # Property Details page property
            {
                'title': '24 New Street Miami, OR 24560',
                'category': 'apartment',
                'category_display': 'Apartment',
                'price': 789000.00,
                'bedrooms': 8,
                'bathrooms': 6,
                'area_sqm': 450,
                'floor': '3',
                'parking': 'Yes',
                'payment_process': 'Bank',
                'image': 'properties/single-property.jpg',
                'description': 'Get the best villa agency HTML CSS Bootstrap template for your company website. Highly rated design, perfect room spacing, expansive living halls, high floor location, and maximum security 24/7.',
                'show_in_banner': False,
                'is_featured': False,
                'is_best_deal': False
            }
        ]

        for prop_info in properties_data:
            prop, created = Property.objects.get_or_create(
                title=prop_info['title'],
                defaults=prop_info
            )
            if created:
                self.stdout.write(f"Seeded property: {prop.title}")
            else:
                self.stdout.write(f"Property already exists: {prop.title}")

        self.stdout.write(self.style.SUCCESS("Database seeding completed successfully!"))

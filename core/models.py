from django.db import models
from django.utils.text import slugify

class Property(models.Model):
    CATEGORY_CHOICES = [
        ('apartment', 'Apartment'),
        ('villa', 'Villa House'),
        ('penthouse', 'Penthouse'),
        ('condo', 'Modern Condo'),
    ]

    title = models.CharField(max_length=200, help_text="e.g. 18 New Street Miami, OR 97219")
    slug = models.SlugField(unique=True, blank=True, help_text="Used in URLs. Leave blank to auto-generate.")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='villa')
    category_display = models.CharField(max_length=50, default="Luxury Villa", help_text="Label shown on card, e.g. Luxury Villa")
    price = models.DecimalField(max_digits=12, decimal_places=2, help_text="Price in USD, e.g. 2264000.00")
    bedrooms = models.PositiveIntegerField(default=1)
    bathrooms = models.PositiveIntegerField(default=1)
    area_sqm = models.PositiveIntegerField(help_text="Area in square meters, e.g. 545")
    floor = models.CharField(max_length=50, default="3", help_text="e.g. 3 or 25th")
    parking = models.CharField(max_length=50, default="Yes", help_text="e.g. 6 spots, 2 cars, or Yes")
    payment_process = models.CharField(max_length=100, default="Bank", help_text="e.g. Bank, Credit Card, Negotiable")
    
    image = models.ImageField(upload_to='properties/')
    description = models.TextField()
    
    # Homepage custom displays
    show_in_banner = models.BooleanField(default=False, help_text="Show this property in the main homepage slider")
    banner_title = models.CharField(max_length=200, blank=True, help_text="e.g. Hurry! Get the Best Villa for you")
    banner_subtitle = models.CharField(max_length=100, blank=True, help_text="e.g. Toronto, Canada")
    
    is_featured = models.BooleanField(default=False, help_text="Display in the Featured section on the home page")
    is_best_deal = models.BooleanField(default=False, help_text="Display in the Best Deal tabs on the home page")
    
    video_url = models.URLField(default="https://youtube.com", help_text="YouTube URL for video section")
    map_embed_url = models.TextField(
        default="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d12469.776493332698!2d-80.14036379941481!3d25.907788681148624!2m3!1f357.26927939317244!2f20.870722720054623!3f0!3m2!1i1024!2i768!4f35!3m3!1m2!1s0x88d9add4b4ac788f%3A0xe77469d09480fcdb!2sSunny%20Isles%20Beach!5e1!3m2!1sen!2sth!4v1642869952544!5m2!1sen!2sth",
        help_text="Google Maps embed iframe URL or src link"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    @property
    def formatted_price(self):
        return f"${self.price:,.0f}".replace(",", ".")

    @property
    def isotope_class(self):
        mapping = {
            'apartment': 'adv',
            'villa': 'str',
            'penthouse': 'rac',
            'condo': 'adv rac'
        }
        return mapping.get(self.category, 'adv')

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            # Make sure it's unique
            slug = base_slug
            counter = 1
            while Property.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.get_category_display()} - {self.title}"
        
    class Meta:
        verbose_name_plural = "Properties"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True, null=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} - {self.email}"


class VisitSchedule(models.Model):
    property = models.ForeignKey(Property, on_delete=models.SET_NULL, null=True, blank=True, related_name='visits')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    visit_date = models.DateField()
    message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        property_str = self.property.title if self.property else "General Visit"
        return f"Schedule for {property_str} by {self.name} on {self.visit_date}"


class SiteSetting(models.Model):
    # General Branding
    site_name = models.CharField(max_length=100, default="Villa Agency")
    logo_text = models.CharField(max_length=50, default="Villa")
    logo_image = models.ImageField(upload_to='site_settings/', blank=True, null=True, help_text="Optional. If provided, replaces Logo text.")
    favicon = models.ImageField(upload_to='site_settings/', blank=True, null=True, help_text="Optional. Website Favicon.")

    # Contact Info
    phone = models.CharField(max_length=50, default="010-020-0340")
    email = models.EmailField(default="info@villa.co")
    address = models.CharField(max_length=255, default="Sunny Isles Beach, FL 33160")

    # Social Media
    facebook_url = models.URLField(default="#", blank=True)
    twitter_url = models.URLField(default="https://x.com/minthu", blank=True)
    linkedin_url = models.URLField(default="#", blank=True)
    instagram_url = models.URLField(default="#", blank=True)

    # Accordions (Featured Section)
    accordion1_title = models.CharField(max_length=200, default="Best useful links ?")
    accordion1_content = models.TextField(default="Get <strong>the best villa</strong> website template in HTML CSS and Bootstrap for your business. TemplateMo provides you the <a href=\"https://www.google.com/search?q=best+free+css+templates\" target=\"_blank\">best free CSS templates</a> in the world. Please tell your friends about it.")

    accordion2_title = models.CharField(max_length=200, default="How does this work ?")
    accordion2_content = models.TextField(default="Dolor <strong>almesit amet</strong>, consectetur adipiscing elit, sed doesn't eiusmod tempor incididunt ut labore consectetur <code>adipiscing</code> elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.")

    accordion3_title = models.CharField(max_length=200, default="Why is Villa Agency the best ?")
    accordion3_content = models.TextField(default="Dolor <strong>almesit amet</strong>, consectetur adipiscing elit, sed doesn't eiusmod tempor incididunt ut labore consectetur <code>adipiscing</code> elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.")

    # Counters (Fun Facts)
    counter1_value = models.PositiveIntegerField(default=34)
    counter1_label = models.CharField(max_length=50, default="Buildings Finished Now")

    counter2_value = models.PositiveIntegerField(default=12)
    counter2_label = models.CharField(max_length=50, default="Years Experience")

    counter3_value = models.PositiveIntegerField(default=24)
    counter3_label = models.CharField(max_length=50, default="Awards Won 2023")

    # Content Pages Extra
    contact_description = models.TextField(default="When you really need to download free CSS templates, please remember our website TemplateMo. Also, tell your friends about our website. Thank you for visiting. There is a variety of Bootstrap HTML CSS templates on our website. If you need more information, please contact us.")
    copyright_text = models.CharField(max_length=255, default="Copyright © 2048 Villa Agency Co., Ltd. All rights reserved.")

    def __str__(self):
        return f"{self.site_name} Settings"

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"


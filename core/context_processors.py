from .models import Property, SiteSetting

def global_settings(request):
    # Grab the first property slug to use as the default link for 'Property Details' in the nav bar
    first_prop = Property.objects.order_by('id').first()
    default_slug = first_prop.slug if first_prop else None
    
    # Grab all properties for the schedule visit modal
    all_properties = Property.objects.all()

    # Get or create the singleton SiteSetting instance
    site_setting = SiteSetting.objects.first()
    if not site_setting:
        site_setting = SiteSetting.objects.create()
    
    return {
        'default_property_slug': default_slug,
        'all_properties': all_properties,
        'site_settings': site_setting,
    }


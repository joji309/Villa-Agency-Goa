from django.contrib import admin
from .models import Property, ContactMessage, VisitSchedule, SiteSetting

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = (
        'title', 
        'category', 
        'category_display', 
        'price', 
        'area_sqm', 
        'show_in_banner', 
        'is_featured', 
        'is_best_deal'
    )
    list_filter = ('category', 'show_in_banner', 'is_featured', 'is_best_deal')
    search_fields = ('title', 'description', 'category_display')
    prepopulated_fields = {'slug': ('title',)}
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'category', 'category_display', 'price', 'description', 'image')
        }),
        ('Property Specifications', {
            'fields': ('bedrooms', 'bathrooms', 'area_sqm', 'floor', 'parking', 'payment_process')
        }),
        ('Homepage Layout & Toggles', {
            'fields': ('show_in_banner', 'banner_title', 'banner_subtitle', 'is_featured', 'is_best_deal')
        }),
        ('Media & Map embeds', {
            'fields': ('video_url', 'map_embed_url')
        }),
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')
    
    # Restrict permissions: Contact messages shouldn't be edited by admin, only reviewed and deleted!
    def has_add_permission(self, request):
        return False
        
    def has_change_permission(self, request, obj=None):
        return False


@admin.register(VisitSchedule)
class VisitScheduleAdmin(admin.ModelAdmin):
    list_display = ('property', 'name', 'email', 'phone', 'visit_date', 'created_at')
    list_filter = ('visit_date', 'property', 'created_at')
    search_fields = ('name', 'email', 'phone', 'message')
    readonly_fields = ('created_at',)


from django.shortcuts import redirect
from django.urls import reverse

@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    fieldsets = (
        ('General Branding', {
            'fields': ('site_name', 'logo_text', 'logo_image', 'favicon')
        }),
        ('Contact Information', {
            'fields': ('phone', 'email', 'address')
        }),
        ('Social Links', {
            'fields': ('facebook_url', 'twitter_url', 'linkedin_url', 'instagram_url')
        }),
        ('Home & Inner Pages Content', {
            'fields': ('contact_description', 'copyright_text')
        }),
        ('Featured Section Accordions', {
            'fields': (
                'accordion1_title', 'accordion1_content',
                'accordion2_title', 'accordion2_content',
                'accordion3_title', 'accordion3_content'
            )
        }),
        ('Fun Facts Counter Section', {
            'fields': (
                'counter1_value', 'counter1_label',
                'counter2_value', 'counter2_label',
                'counter3_value', 'counter3_label'
            )
        }),
    )

    def has_add_permission(self, request):
        return not SiteSetting.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = SiteSetting.objects.first()
        if obj:
            return redirect(reverse('admin:core_sitesetting_change', args=[obj.pk]))
        return super().changelist_view(request, extra_context)


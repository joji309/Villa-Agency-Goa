from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Property, ContactMessage, VisitSchedule
from .forms import ContactMessageForm, VisitScheduleForm
from django.contrib.auth import logout

def home(request):
    banner_properties = Property.objects.filter(show_in_banner=True)
    featured_property = Property.objects.filter(is_featured=True).first()
    
    # Grab Best Deals per category
    apartment_deal = Property.objects.filter(is_best_deal=True, category='apartment').first()
    villa_deal = Property.objects.filter(is_best_deal=True, category='villa').first()
    penthouse_deal = Property.objects.filter(is_best_deal=True, category='penthouse').first()
    
    latest_properties = Property.objects.all().order_by('-created_at')[:6]
    contact_form = ContactMessageForm()
    
    context = {
        'banner_properties': banner_properties,
        'featured_property': featured_property,
        'apartment_deal': apartment_deal,
        'villa_deal': villa_deal,
        'penthouse_deal': penthouse_deal,
        'latest_properties': latest_properties,
        'contact_form': contact_form,
    }
    return render(request, 'index.html', context)


def properties_list(request):
    all_properties = Property.objects.all().order_by('-created_at')
    context = {
        'all_properties': all_properties,
    }
    return render(request, 'properties.html', context)


def property_detail(request, slug):
    property_obj = get_object_or_404(Property, slug=slug)
    
    # Best Deals for the bottom recommendation section
    apartment_deal = Property.objects.filter(is_best_deal=True, category='apartment').first()
    villa_deal = Property.objects.filter(is_best_deal=True, category='villa').first()
    penthouse_deal = Property.objects.filter(is_best_deal=True, category='penthouse').first()
    
    context = {
        'property': property_obj,
        'apartment_deal': apartment_deal,
        'villa_deal': villa_deal,
        'penthouse_deal': penthouse_deal,
    }
    return render(request, 'property-details.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            message = form.save()
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'name': message.name,
                    'message': 'Your message has been received! Our agents will get back to you shortly.'
                })
            return redirect('contact')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': False,
                    'errors': form.errors
                })
    else:
        form = ContactMessageForm()
    
    # We can pass a featured property to get its custom Google maps / etc.
    featured_property = Property.objects.filter(is_featured=True).first()
    context = {
        'contact_form': form,
        'featured_property': featured_property,
    }
    return render(request, 'contact.html', context)


def schedule_visit(request):
    if request.method == 'POST':
        form = VisitScheduleForm(request.POST)
        if form.is_valid():
            schedule = form.save()
            prop_title = schedule.property.title if schedule.property else 'General Inquiry'
            return JsonResponse({
                'success': True,
                'message': f'Tour request for "{prop_title}" successfully submitted! We will contact you soon.'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'message': 'Invalid Request'}, status=400)


def admin_logout_redirect(request):
    """Log out the user and redirect to the admin login page with next=/admin/."""
    logout(request)
    try:
        from django.urls import reverse
        login_url = reverse('admin:login')
    except Exception:
        login_url = '/admin/login/'
    return redirect(f"{login_url}?next=/admin/")





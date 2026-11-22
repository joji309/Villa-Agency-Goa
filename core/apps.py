from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        # Register compatibility template filter for length_is (removed in Django 6.0, used by Jazzmin)
        from django.template.defaultfilters import register
        
        @register.filter(name='length_is', is_safe=False)
        def length_is(value, arg):
            try:
                return len(value) == int(arg)
            except (TypeError, ValueError):
                return False


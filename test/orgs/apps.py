from django.apps import AppConfig


class OrgsConfig(AppConfig):
    default_auto_fields = "django.db.models.BigAutoField"
    name = 'orgs'

    def ready(self):
        import orgs.signals

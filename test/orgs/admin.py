from django.contrib import admin
from .models import Organization , Practice , Procedure , Patient , Claim 

# Register your models here.

admin.site.register(Claim)
admin.site.register(Patient)
admin.site.register(Organization)
admin.site.register(Practice)
admin.site.register(Procedure)
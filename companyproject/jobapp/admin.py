from django.contrib import admin
from .models import *
# Register your models here.
class HydAdmin(admin.ModelAdmin):
    Hyd_list=['tittle','date','eligibility','company','email','phoneno']
admin.site.register(Hydjobs,HydAdmin)
class PuneAdmin(admin.ModelAdmin):
    Hyd_list=['tittle','date','eligibility','company','email','phoneno']
admin.site.register(Punejobs,HydAdmin)
class BangAdmin(admin.ModelAdmin):
    Hyd_list=['tittle','date','eligibility','company','email','phoneno']
admin.site.register(Bangjobs,HydAdmin)
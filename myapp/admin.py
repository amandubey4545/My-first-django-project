from django.contrib import admin
from .models import PersonalInformation, BankAccountInformation

# Register your models here.
admin.site.register(PersonalInformation)
admin.site.register(BankAccountInformation)
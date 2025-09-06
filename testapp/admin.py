from django.contrib import admin
from .models import Transaction, FinanceTracker

admin.site.register(Transaction)
admin.site.register(FinanceTracker)
from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Transaction, FinanceTracker

class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = '__all__'

class FinanceTrackerSerializer(serializers.ModelSerializer):
    class Meta:
        model = FinanceTracker
        fields = '__all__'
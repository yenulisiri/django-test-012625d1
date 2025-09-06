from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Transaction, FinanceTracker
from testapp.serializers import TransactionSerializer, FinanceTrackerSerializer
from decimal import Decimal


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_transaction_serializer_valid_data(self):
        data = {
            'transaction_type': 'income',
            'amount': 200.00,
            'description': 'Valid Transaction'
        }
        serializer = TransactionSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        transaction = serializer.save()
        self.assertEqual(transaction.transaction_type, 'income')
        self.assertEqual(transaction.amount, Decimal('200.00'))
        self.assertEqual(transaction.description, 'Valid Transaction')

    def test_transaction_serializer_invalid_data(self):
        data = {
            'transaction_type': 'invalid',
            'amount': 'abc',
            'description': ''
        }
        serializer = TransactionSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('transaction_type', serializer.errors)
        self.assertIn('amount', serializer.errors)

    def test_finance_tracker_serializer_valid_data(self):
        data = {'balance': 1234.56}
        serializer = FinanceTrackerSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        tracker = serializer.save()
        self.assertEqual(tracker.balance, Decimal('1234.56'))

    def test_finance_tracker_serializer_invalid_data(self):
        data = {'balance': 'invalid'}
        serializer = FinanceTrackerSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('balance', serializer.errors)
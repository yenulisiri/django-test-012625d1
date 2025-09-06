from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Transaction, FinanceTracker
from decimal import Decimal


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_transaction_creation(self):
        transaction = Transaction.objects.create(
            transaction_type='income',
            amount=100.00,
            description='Test Income'
        )
        self.assertEqual(transaction.transaction_type, 'income')
        self.assertEqual(transaction.amount, Decimal('100.00'))
        self.assertEqual(transaction.description, 'Test Income')
        self.assertIsNotNone(transaction.timestamp)

    def test_transaction_str_representation(self):
        transaction = Transaction.objects.create(
            transaction_type='expense',
            amount=50.00,
            description='Test Expense'
        )
        self.assertEqual(str(transaction), "Expense: 50.00 - Test Expense")

    def test_finance_tracker_creation(self):
        tracker = FinanceTracker.objects.create(balance=500.00)
        self.assertEqual(tracker.balance, Decimal('500.00'))

    def test_finance_tracker_default_balance(self):
        tracker = FinanceTracker.objects.create()
        self.assertEqual(tracker.balance, Decimal('0.00'))

    def test_finance_tracker_str_representation(self):
        tracker = FinanceTracker.objects.create(balance=750.50)
        self.assertEqual(str(tracker), "Finance Tracker (Balance: 750.50)")
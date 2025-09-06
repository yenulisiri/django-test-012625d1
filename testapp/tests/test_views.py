from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Transaction, FinanceTracker
from decimal import Decimal


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.tracker_url = reverse('finance-tracker')
        self.transaction_url = reverse('transaction-list')
        self.clear_url = reverse('clear-data')

    def test_get_finance_tracker(self):
        response = self.client.get(self.tracker_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['balance'], '0.00')  # Default balance

    def test_get_transaction_list(self):
        Transaction.objects.create(transaction_type='income', amount=100, description='Test')
        response = self.client.get(self.transaction_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_income_transaction(self):  # TC_FIN_001
        data = {'transaction_type': 'income', 'amount': 1000, 'description': 'Salary'}
        response = self.client.post(self.transaction_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        tracker = FinanceTracker.objects.first()
        self.assertEqual(tracker.balance, Decimal('1000.00'))

        transactions = Transaction.objects.all()
        self.assertEqual(len(transactions), 1)
        self.assertEqual(transactions[0].transaction_type, 'income')
        self.assertEqual(transactions[0].amount, Decimal('1000.00'))
        self.assertEqual(transactions[0].description, 'Salary')

    def test_create_expense_transaction(self):  # TC_FIN_002
        data = {'transaction_type': 'income', 'amount': 1000, 'description': 'Initial Income'}
        self.client.post(self.transaction_url, data, format='json')

        data = {'transaction_type': 'expense', 'amount': 200, 'description': 'Groceries'}
        response = self.client.post(self.transaction_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        tracker = FinanceTracker.objects.first()
        self.assertEqual(tracker.balance, Decimal('800.00'))

        transactions = Transaction.objects.all()
        self.assertEqual(len(transactions), 2)

    def test_create_expense_insufficient_balance(self):  # TC_FIN_003
        data = {'transaction_type': 'expense', 'amount': 200, 'description': 'Electronics'}
        response = self.client.post(self.transaction_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Insufficient balance')

        tracker = FinanceTracker.objects.first()
        self.assertEqual(tracker.balance, Decimal('0.00'))

        transactions = Transaction.objects.count()
        self.assertEqual(transactions, 0)

    def test_clear_data(self):
        Transaction.objects.create(transaction_type='income', amount=100, description='Test')
        tracker = FinanceTracker.objects.first()
        tracker.balance = 50
        tracker.save()

        response = self.client.post(self.clear_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['message'], 'Data cleared successfully')

        self.assertEqual(Transaction.objects.count(), 0)
        tracker = FinanceTracker.objects.first()
        self.assertEqual(tracker.balance, Decimal('0.00'))
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Transaction, FinanceTracker
from .serializers import TransactionSerializer, FinanceTrackerSerializer
from decimal import Decimal

class FinanceTrackerAPIView(APIView):
    def get(self, request):
        tracker = FinanceTracker.objects.first() # Assuming single tracker instance
        if not tracker:
            tracker = FinanceTracker.objects.create()
        serializer = FinanceTrackerSerializer(tracker)
        return Response(serializer.data)

class TransactionAPIView(APIView):
    def get(self, request):
        transactions = Transaction.objects.all().order_by('-timestamp')
        serializer = TransactionSerializer(transactions, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TransactionSerializer(data=request.data)
        if serializer.is_valid():
            transaction = serializer.save()
            tracker = FinanceTracker.objects.first()
            if not tracker:
                tracker = FinanceTracker.objects.create()

            if transaction.transaction_type == 'income':
                tracker.balance += transaction.amount
            elif transaction.transaction_type == 'expense':
                if tracker.balance < transaction.amount:
                    return Response({"error": "Insufficient balance"}, status=status.HTTP_400_BAD_REQUEST)
                tracker.balance -= transaction.amount
            tracker.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ClearDataAPIView(APIView):
    def post(self, request):
        Transaction.objects.all().delete()
        tracker = FinanceTracker.objects.first()
        if tracker:
            tracker.balance = Decimal('0.00')
            tracker.save()
        return Response({"message": "Data cleared successfully"}, status=status.HTTP_200_OK)
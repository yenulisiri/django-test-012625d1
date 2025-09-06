from django.urls import path
from . import views

urlpatterns = [
    path('tracker/', views.FinanceTrackerAPIView.as_view(), name='finance-tracker'),
    path('transactions/', views.TransactionAPIView.as_view(), name='transaction-list'),
    path('clear/', views.ClearDataAPIView.as_view(), name='clear-data'),
]
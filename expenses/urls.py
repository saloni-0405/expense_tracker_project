from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_expense_view, name='add-expense'),
    path('list/', views.expense_list_view, name='expense-list'),
    path('delete/<int:expense_id>/', views.delete_expense_view, name='delete-expense'),
    path('summary/', views.expense_summary_view, name='expense-summary'),
]


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ExpenseForm


@login_required(login_url='login')
def add_expense_view(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)

        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('add-expense')

    else:
        form = ExpenseForm()

    return render(request, 'expenses/add_expense.html', {'form': form})

from .models import Expense

@login_required(login_url='login')
def expense_list_view(request):
    expenses = Expense.objects.filter(user=request.user).order_by('-date')
    return render(request, 'expenses/expense_list.html', {'expenses': expenses})

from django.shortcuts import get_object_or_404

@login_required(login_url='login')
def delete_expense_view(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id, user=request.user)
    expense.delete()
    return redirect('expense-list')
from django.db.models import Sum

@login_required(login_url='login')
def expense_summary_view(request):
    expenses = Expense.objects.filter(user=request.user)

    total_expense = expenses.aggregate(total=Sum('amount'))['total'] or 0

    category_summary = (
        expenses.values('category')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )

    return render(
        request,
        'expenses/expense_summary.html',
        {
            'total_expense': total_expense,
            'category_summary': category_summary,
        }
    )





from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Avg
from django.db.models.functions import TruncMonth
from expense.models import Expense
from income.models import Income


@login_required(login_url='login')
def summary_report(request):
    """Display enhanced summary report with financial overview"""
    # Basic totals
    total_income = Income.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    total_expense = Expense.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    profit = total_income - total_expense
    
    # Count transactions
    income_count = Income.objects.count()
    expense_count = Expense.objects.count()
    total_transactions = income_count + expense_count
    
    # Average calculations
    avg_income = Income.objects.aggregate(Avg('amount'))['amount__avg'] or 0
    avg_expense = Expense.objects.aggregate(Avg('amount'))['amount__avg'] or 0
    
    context = {
        'total_income': total_income,
        'total_expense': total_expense,
        'profit': profit,
        'total_transactions': total_transactions,
        'income_count': income_count,
        'expense_count': expense_count,
        'avg_income': avg_income,
        'avg_expense': avg_expense,
    }
    return render(request, 'reports/summary.html', context)


@login_required(login_url='login')
def monthly_report(request):
    """Display monthly report with income and expense breakdown"""
    monthly_income = Income.objects.annotate(
        month=TruncMonth('date')
    ).values('month').annotate(
        total=Sum('amount')
    ).order_by('month')
    
    monthly_expense = Expense.objects.annotate(
        month=TruncMonth('date')
    ).values('month').annotate(
        total=Sum('amount')
    ).order_by('month')
    
    context = {
        'monthly_income': monthly_income,
        'monthly_expense': monthly_expense,
    }
    return render(request, 'reports/monthly.html', context)
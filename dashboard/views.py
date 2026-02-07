from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from expense.models import Expense
from income.models import Income


@login_required(login_url='login')
def dashboard(request):
    """Display dashboard with financial summary"""
    total_income = Income.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    total_expense = Expense.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    profit = total_income - total_expense
    
    context = {
        'total_income': total_income,
        'total_expense': total_expense,
        'profit': profit,
    }
    return render(request, 'dashboard/home.html', context)
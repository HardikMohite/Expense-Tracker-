from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Expense
from business.models import Business


@login_required(login_url='login')
def expense_list(request):
    """
    Display all expenses with total
    """
    expenses = Expense.objects.all().select_related('business').order_by('-date')
    total_expenses = sum(expense.amount for expense in expenses)
    context = {
        'expenses': expenses,
        'total_expenses': total_expenses
    }
    return render(request, 'expense/expense_list.html', context)


@login_required(login_url='login')
def expense_add(request):
    """
    Handle adding a new expense
    """
    # Fetch businesses for the dropdown
    businesses = Business.objects.all()
    
    if request.method == 'POST':
        business_id = request.POST.get('business')
        date = request.POST.get('date')
        category = request.POST.get('category')
        amount = request.POST.get('amount')
        payment_mode = request.POST.get('payment_mode')
        description = request.POST.get('description', '')

        if business_id and date and category and amount and payment_mode:
            try:
                business = Business.objects.get(id=business_id)
                Expense.objects.create(
                    business=business,
                    date=date,
                    category=category,
                    amount=amount,
                    payment_mode=payment_mode,
                    description=description
                )
                messages.success(request, 'Expense added successfully!')
                return redirect('expense_list')
            except Business.DoesNotExist:
                messages.error(request, 'Business not found.')
        else:
            messages.error(request, 'All required fields must be filled.')
    
    context = {'businesses': businesses}
    return render(request, 'expense/expense_add.html', context)
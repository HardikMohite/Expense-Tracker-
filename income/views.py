from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Income
from business.models import Business


@login_required(login_url='login')
def income_list(request):
    """
    Display list of all incomes with total
    """
    incomes = Income.objects.all().select_related('business').order_by('-date')
    total_income = sum(income.amount for income in incomes)
    context = {
        'incomes': incomes,
        'total_income': total_income
    }
    return render(request, 'income/income_list.html', context)


@login_required(login_url='login')
def income_add(request):
    """
    Add a new income record
    """
    businesses = Business.objects.all()

    if request.method == 'POST':
        business_id = request.POST.get('business')
        date = request.POST.get('date')
        source = request.POST.get('source')
        amount = request.POST.get('amount')
        description = request.POST.get('description', '')

        if business_id and date and source and amount:
            try:
                business = Business.objects.get(id=business_id)
                Income.objects.create(
                    business=business,
                    date=date,
                    source=source,
                    amount=amount,
                    description=description
                )
                messages.success(request, 'Income added successfully!')
                return redirect('income_list')
            except Business.DoesNotExist:
                messages.error(request, 'Selected business does not exist.')
            except Exception as e:
                messages.error(request, f'Error adding income: {str(e)}')
        else:
            messages.error(request, 'Please fill in all required fields.')

    context = {
        'businesses': businesses
    }
    return render(request, 'income/income_add.html', context)
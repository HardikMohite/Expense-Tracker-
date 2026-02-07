from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Business


@login_required(login_url='login')
def business_list(request):
    """
    Display only the current user's businesses
    """
    businesses = Business.objects.filter(user=request.user)
    context = {
        'businesses': businesses
    }
    return render(request, 'business/business_list.html', context)


@login_required(login_url='login')
def business_add(request):
    """
    Handle adding a new business
    """
    if request.method == 'POST':
        business_name = request.POST.get('name')
        owner_name = request.POST.get('owner_name')
        business_type = request.POST.get('business_type')
        address = request.POST.get('address')
        contact_number = request.POST.get('contact_number')

        if business_name and owner_name and business_type and address and contact_number:
            Business.objects.create(
                user=request.user,  # Assign current user
                business_name=business_name,
                owner_name=owner_name,
                business_type=business_type,
                address=address,
                contact_number=contact_number
            )
            messages.success(request, 'Business added successfully!')
            return redirect('business_list')
        else:
            messages.error(request, 'All fields are required.')
    
    return render(request, 'business/business_add.html')
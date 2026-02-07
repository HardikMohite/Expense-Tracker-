from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .models import UserProfile
from django.db import transaction


def home(request):
    """Landing page - redirect based on authentication status"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    else:
        return redirect('login')


def user_login(request):
    """Enhanced login view with username existence check"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Check if username exists
        if not User.objects.filter(username=username).exists():
            messages.warning(request, f'Username "{username}" does not exist. Please register first.')
            # Store the username to pre-fill registration form
            request.session['register_username'] = username
            return redirect('register')
        
        # Authenticate user
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            
            # Redirect based on user type
            if hasattr(user, 'profile') and user.profile.is_admin():
                return redirect('admin_dashboard')  # Will create this later
            else:
                return redirect('dashboard')
        else:
            messages.error(request, 'Invalid password. Please try again.')
            return redirect('login')
    
    return render(request, 'accounts/login.html')


def register(request):
    """Enhanced registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    # Get pre-filled username from session if redirected from login
    prefilled_username = request.session.pop('register_username', '')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        phone_number = request.POST.get('phone_number', '')
        
        # Validation
        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return redirect('register')
        
        if len(password) < 8:
            messages.error(request, 'Password must be at least 8 characters long!')
            return redirect('register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return redirect('register')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return redirect('register')
        
        # Create user and profile in a transaction
        try:
            with transaction.atomic():
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                    first_name=first_name,
                    last_name=last_name
                )
                
                # Update profile with additional info
                if hasattr(user, 'profile'):
                    user.profile.phone_number = phone_number
                    user.profile.user_type = 'USER'  # Default to regular user
                    user.profile.save()
                
                messages.success(request, 'Account created successfully! Please login.')
                return redirect('login')
                
        except Exception as e:
            messages.error(request, f'Error creating account: {str(e)}')
            return redirect('register')
    
    context = {
        'prefilled_username': prefilled_username
    }
    return render(request, 'accounts/register.html', context)


@login_required(login_url='login')
def profile_view(request):
    """User profile view"""
    user = request.user
    
    if request.method == 'POST':
        # Update user information
        user.first_name = request.POST.get('first_name', '')
        user.last_name = request.POST.get('last_name', '')
        user.email = request.POST.get('email', '')
        
        # Update profile information
        user.profile.phone_number = request.POST.get('phone_number', '')
        user.profile.address = request.POST.get('address', '')
        
        try:
            user.save()
            user.profile.save()
            messages.success(request, 'Profile updated successfully!')
        except Exception as e:
            messages.error(request, f'Error updating profile: {str(e)}')
        
        return redirect('profile')
    
    context = {
        'user': user
    }
    return render(request, 'accounts/profile.html', context)


@login_required(login_url='login')
def change_password(request):
    """Change password view"""
    if request.method == 'POST':
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        
        if not request.user.check_password(old_password):
            messages.error(request, 'Old password is incorrect!')
            return redirect('change_password')
        
        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match!')
            return redirect('change_password')
        
        if len(new_password) < 8:
            messages.error(request, 'Password must be at least 8 characters long!')
            return redirect('change_password')
        
        request.user.set_password(new_password)
        request.user.save()
        
        # Re-authenticate user
        user = authenticate(username=request.user.username, password=new_password)
        login(request, user)
        
        messages.success(request, 'Password changed successfully!')
        return redirect('profile')
    
    return render(request, 'accounts/change_password.html')


def user_logout(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps


def admin_required(view_func):
    """
    Decorator to ensure user is logged in and has admin privileges
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Please login to access this page.')
            return redirect('login')
        
        if not hasattr(request.user, 'profile') or not request.user.profile.is_admin():
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('dashboard')
        
        return view_func(request, *args, **kwargs)
    
    return wrapper


def user_required(view_func):
    """
    Decorator to ensure user is logged in (works for both admin and regular users)
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Please login to access this page.')
            return redirect('login')
        
        return view_func(request, *args, **kwargs)
    
    return wrapper


def check_username_exists(view_func):
    """
    Decorator to check if username exists, if not redirect to registration
    This can be used on login page
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.method == 'POST':
            username = request.POST.get('username', '')
            from django.contrib.auth.models import User
            
            if username and not User.objects.filter(username=username).exists():
                messages.warning(request, f'Username "{username}" does not exist. Please register first.')
                return redirect('register')
        
        return view_func(request, *args, **kwargs)
    
    return wrapper
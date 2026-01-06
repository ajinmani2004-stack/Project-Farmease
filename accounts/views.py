from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model  # use this for custom user model
from django.http import JsonResponse

User = get_user_model()  # now points to your CustomUser

# -----------------------------
# Registration View
# -----------------------------
def register_view(request):

    if request.method == "POST":
        first_name = request.POST.get('first_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Password match check
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        # Check username/email uniqueness
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return redirect('signup')
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('signup')

        # Create user with default role 'user'
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            role='user'  # default role
        )

        messages.success(request, "Account created successfully! Please login.")
        return redirect('login')

    return render(request, 'accounts/register.html')


# -----------------------------
# Login View
# -----------------------------
def login_view(request):
    if request.method == "POST":
        # Get the email from the form (matches name="email" in the HTML)
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            # 1. Find the user associated with this email
            user_obj = User.objects.get(email=email)
            
            # 2. Authenticate using the username found and the password provided
            user = authenticate(request, username=user_obj.username, password=password)

            if user is not None:
                login(request, user)

                # Redirect based on role
                if user.role == 'admin':
                    return redirect('admin_dashboard')
                elif user.role == 'consultant':
                    return redirect('consultant_dashboard')
                else:
                    return redirect('index')
            else:
                messages.error(request, "Invalid password")
                return redirect('login')

        except User.DoesNotExist:
            # If no user is found with that email
            messages.error(request, "No account found with this email")
            return redirect('login')

    return render(request, 'accounts/login.html')



# -----------------------------
# Logout View
# -----------------------------
@login_required(login_url='login')
def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('login')


# -----------------------------
# Admin Dashboard
# -----------------------------
@login_required(login_url='login')
def admin_dashboard(request):
    if request.user.role != 'admin':
        messages.error(request, "Access denied!")
        return redirect('login')
    
    # Fetch all users
    users = User.objects.exclude(id=request.user.id).order_by('id')
    context = {
        'users': users
    }
    return render(request, 'accounts/admin_dashboard.html', context)


@login_required(login_url='login')
def ajax_add_user(request):
    if request.user.role != 'admin' or request.method != "POST":
        return JsonResponse({"status": "error", "message": "Access denied"})

    first_name = request.POST.get("first_name")
    username = request.POST.get("username")
    email = request.POST.get("email")
    password = request.POST.get("password")
    confirm_password = request.POST.get("confirm_password")
    role = request.POST.get("role")

    if password != confirm_password:
        return JsonResponse({"status": "error", "message": "Passwords do not match"})

    if User.objects.filter(username=username).exists():
        return JsonResponse({"status": "error", "message": "Username already exists"})

    if User.objects.filter(email=email).exists():
        return JsonResponse({"status": "error", "message": "Email already registered"})

    try:
        User.objects.create_user(
            first_name=first_name,
            username=username,
            email=email,
            password=password,
            role=role
        )
        return JsonResponse({"status": "success"})
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)})


# -----------------------------
# AJAX: Edit User
# -----------------------------
@login_required(login_url='login')
def ajax_edit_user(request):
    if request.user.role != 'admin' or request.method != "POST":
        return JsonResponse({"status": "error", "message": "Access denied"})
    
    user_id = request.POST.get("user_id")
    first_name = request.POST.get("first_name")
    username = request.POST.get("username")
    email = request.POST.get("email")
    role = request.POST.get("role")  # CAPTURE THE ROLE
    password = request.POST.get("password", "")

    try:
        user = User.objects.get(id=user_id)
        user.first_name = first_name
        user.username = username
        user.email = email
        user.role = role  # SAVE THE ROLE
        
        if password:
            user.set_password(password)
            
        user.save()
        return JsonResponse({"status": "success", "message": "User updated successfully!"})
    except User.DoesNotExist:
        return JsonResponse({"status": "error", "message": "User not found"})
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)})

@login_required(login_url='login')
def ajax_delete_user(request):
    if request.user.role != 'admin' or request.method != "POST":
        return JsonResponse({"status": "error", "message": "Access denied"})
    
    user_id = request.POST.get("user_id")
    
    # Safety check: Don't let admin delete themselves
    if int(user_id) == request.user.id:
        return JsonResponse({"status": "error", "message": "You cannot delete your own account!"})

    try:
        user = User.objects.get(id=user_id)
        user.delete()
        return JsonResponse({"status": "success", "message": "User deleted successfully!"})
    except User.DoesNotExist:
        return JsonResponse({"status": "error", "message": "User not found"})


# -----------------------------
# AJAX: Delete User
# -----------------------------
@login_required(login_url='login')
def ajax_delete_user(request):
    if request.user.role != 'admin' or request.method != "POST":
        return JsonResponse({"status": "error", "message": "Access denied"})
    
    user_id = request.POST.get("user_id")
    try:
        user = User.objects.get(id=user_id)
        user.delete()
        return JsonResponse({"status": "success", "message": "User deleted successfully!"})
    except User.DoesNotExist:
        return JsonResponse({"status": "error", "message": "User not found"})


# -----------------------------
# Consultant Dashboard
# -----------------------------
@login_required(login_url='login')
def consultant_dashboard(request):
    if request.user.role != 'consultant':
        messages.error(request, "Access denied!")
        return redirect('login')
    return render(request, 'consultants/pages/consultant_dashboard.html')


# -----------------------------
# User Dashboard
# -----------------------------
@login_required(login_url='login')
def user_dashboard(request):
    if request.user.role != 'user':
        messages.error(request, "Access denied!")
        return redirect('login')
    return render(request, 'accounts/user_dashboard.html')

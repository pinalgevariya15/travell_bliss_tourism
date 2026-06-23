from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import EnquiryForm
from .models import Page, TourPackage, Enquiry, Booking, Issue


def home(request):
    """Homepage showing banner and a few tour packages."""
    packages = TourPackage.objects.all()[:6]
    return render(request, "core/home.html", {"packages": packages})


def page_detail(request, slug: str):
    """Generic page for 'aboutus' and 'contact' content stored in tblpages."""
    page = get_object_or_404(Page, type=slug)
    return render(request, "core/page_detail.html", {"page": page})


@require_http_methods(["GET", "POST"])
def contact(request):
    """Contact page: shows content from tblpages + saves enquiries to tblenquiry."""
    page = get_object_or_404(Page, type="contact")

    if request.method == "POST":
        full_name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        mobile = request.POST.get("phone", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()

        if not (full_name and email and subject and message):
            messages.error(request, "Please fill in all required fields.")
        else:
            # Create a new enquiry row
            enquiry = Enquiry(
                full_name=full_name,
                email=email,
                mobile_number=mobile or "",
                subject=subject,
                description=message,
            )
            enquiry.save()
            messages.success(request, "Thank you for contacting us. We will get back to you soon.")
            return redirect("contact")

    return render(request, "core/contact.html", {"page": page})


def enquiry(request):
    """Enquiry page for users to submit questions."""
    if request.method == "POST":
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Enquiry Successfully Submitted")
            return redirect("enquiry")
    else:
        form = EnquiryForm()

    return render(request, "core/enquiry.html", {"form": form})


@require_http_methods(["GET", "POST"])
def user_login(request):
    """User login using Django's auth system (separate from old PHP hashes)."""
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        messages.error(request, "Invalid username or password.")

    return render(request, "core/login.html")


def user_logout(request):
    logout(request)
    return redirect("home")


@login_required
def dashboard(request):
    """Simple user dashboard placeholder."""
    return render(request, "core/dashboard.html")


def package_list(request):
    """Show all tour packages."""
    packages = TourPackage.objects.all()
    return render(request, "core/package_list.html", {"packages": packages})


def package_detail(request, pk):
    """Show package details and booking form."""
    package = get_object_or_404(TourPackage, pk=pk)
    
    if request.method == "POST" and request.user.is_authenticated:
        from_date = request.POST.get("fromdate", "").strip()
        to_date = request.POST.get("todate", "").strip()
        
        if from_date and to_date:
            booking = Booking(
                package=package,
                user_email=request.user.email,
                from_date=from_date,
                to_date=to_date,
                status=0
            )
            booking.save()
            messages.success(request, "Booked Successfully!")
            return redirect("package_detail", pk=pk)
        else:
            messages.error(request, "Please select both from and to dates.")
    
    return render(request, "core/package_detail.html", {"package": package})


@require_http_methods(["GET", "POST"])
def signup(request):
    """User registration."""
    if request.user.is_authenticated:
        return redirect("home")
    
    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        mobile_number = request.POST.get("mobile_number", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        
        if not (full_name and email and password):
            messages.error(request, "Please fill in all required fields.")
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
        else:
            # Create Django User
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=full_name
            )
            messages.success(request, "You are successfully registered. Now you can login.")
            return redirect("home")
    
    return redirect("home")


@login_required
def profile(request):
    """Update user profile."""
    # Note: In a real app we would use a ModelForm
    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        mobile_number = request.POST.get("mobile_number", "").strip()
        
        user = request.user
        user.first_name = full_name
        # Store mobile in a profile model properly, but for now we might skip or put in last_name if needed
        # Or just update what is available in standard User model
        user.save()
        messages.success(request, "Profile Updated Successfully")
        return redirect("profile")
        
    return render(request, "core/profile.html")


@login_required
def change_password(request):
    """Change user password."""
    if request.method == "POST":
        password = request.POST.get("password", "")
        newpassword = request.POST.get("newpassword", "")
        confirmpassword = request.POST.get("confirmpassword", "")
        
        user = request.user
        if not user.check_password(password):
             messages.error(request, "Your current password is wrong")
        elif newpassword != confirmpassword:
             messages.error(request, "New Password and Confirm Password do not match")
        else:
            user.set_password(newpassword)
            user.save()
            # update_session_auth_hash(request, user) # Important to keep user logged in
            login(request, user)
            messages.success(request, "Password Changed Successfully")
            return redirect("change_password")
            
    return render(request, "core/change_password.html")


@login_required
def tour_history(request):
    """Show user's booking history."""
    # Filter bookings by user email since we don't have a direct user foreign key on Booking yet
    bookings = Booking.objects.filter(user_email=request.user.email).order_by("-reg_date")
    return render(request, "core/tour_history.html", {"bookings": bookings})


@login_required
def issues(request):
    """View raised issues (Table)."""
    issues_list = Issue.objects.filter(user_email=request.user.email).order_by("-posting_date")
    return render(request, "core/issues.html", {"issues": issues_list})


@login_required
def create_issue(request):
    """Raise a new issue (Form)."""
    if request.method == "POST":
        issue_type = request.POST.get("issue", "")
        description = request.POST.get("description", "")
        
        Issue.objects.create(
            user_email=request.user.email,
            issue=issue_type,
            description=description
        )
        messages.success(request, "Issue successfully submitted")
        return redirect("issues") # Redirect to the list view after submission

    return render(request, "core/create_issue.html")

@login_required
def enquiry_history(request):
    """View past enquiries (Table)."""
    enquiries = Enquiry.objects.filter(email=request.user.email).order_by("-posting_date")
    return render(request, "core/enquiry_history.html", {"enquiries": enquiries})


@login_required
def download_ticket(request, pk):
    """View to show booking ticket."""
    booking = get_object_or_404(Booking, pk=pk, user_email=request.user.email)
    
    if booking.status != 1:
        messages.error(request, "Ticket is not generated for this booking yet (Not Confirmed).")
        return redirect("tour_history")
        
    return render(request, "core/ticket.html", {"booking": booking})
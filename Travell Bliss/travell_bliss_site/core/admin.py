from django.contrib import admin
from .models import Admin, TourPackage, Booking, Enquiry, Issue, Page, SiteUser


@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    list_display = ['name', 'package_type', 'location', 'price', 'created_at']
    list_filter = ['package_type', 'location']
    search_fields = ['name', 'location']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['user_email', 'package', 'from_date', 'to_date', 'status', 'reg_date']
    list_filter = ['status', 'reg_date']
    search_fields = ['user_email']


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'subject', 'posting_date', 'status']
    list_filter = ['status', 'posting_date']
    search_fields = ['full_name', 'email', 'subject']


@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ['user_email', 'issue', 'posting_date', 'admin_remark_date']
    list_filter = ['posting_date']
    search_fields = ['user_email', 'issue']


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ['type']
    search_fields = ['type']


@admin.register(SiteUser)
class SiteUserAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'mobile_number', 'reg_date']
    search_fields = ['full_name', 'email']


@admin.register(Admin)
class AdminAdmin(admin.ModelAdmin):
    list_display = ['username', 'name', 'email', 'mobile_number']
    search_fields = ['username', 'name', 'email']

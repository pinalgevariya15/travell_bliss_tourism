from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("signup/", views.signup, name="signup"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("about/", views.page_detail, {"slug": "aboutus"}, name="about"),
    path("contact/", views.contact, name="contact"),
    path("enquiry/", views.enquiry, name="enquiry"),
    path("packages/", views.package_list, name="package_list"),
    path("package/<int:pk>/", views.package_detail, name="package_detail"),
    path("profile/", views.profile, name="profile"),
    path("change-password/", views.change_password, name="change_password"),
    path("tour-history/", views.tour_history, name="tour_history"),
    path("issues/", views.issues, name="issues"),
    path("write-us/", views.create_issue, name="create_issue"),
    path("enquiry-history/", views.enquiry_history, name="enquiry_history"),
    path("ticket/<int:pk>/", views.download_ticket, name="download_ticket"),
]


from django.db import models


class Admin(models.Model):
    username = models.CharField(max_length=100, blank=True, null=True)
    name = models.CharField(max_length=250, blank=True, null=True)
    email = models.EmailField(max_length=250, blank=True, null=True)
    mobile_number = models.BigIntegerField(blank=True, null=True)
    password = models.CharField(max_length=100, blank=True, null=True)
    updation_date = models.DateTimeField(auto_now=True, blank=True, null=True)

    class Meta:
        db_table = "admin"


class TourPackage(models.Model):
    name = models.CharField(max_length=200)
    package_type = models.CharField(max_length=150, blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    price = models.IntegerField(default=0)
    features = models.CharField(max_length=255, blank=True, null=True)
    details = models.TextField(blank=True, null=True)
    image = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "tbltourpackages"
        
    def __str__(self):
        return self.name or f"Package {self.id}"
    


class Booking(models.Model):
    package = models.ForeignKey(TourPackage, on_delete=models.CASCADE, blank=True, null=True)
    user_email = models.CharField(max_length=100)
    from_date = models.CharField(max_length=100)
    to_date = models.CharField(max_length=100)
    reg_date = models.DateTimeField(auto_now_add=True)
    status = models.IntegerField(default=0)  # 0=pending, 1=confirmed
    cancelled_by = models.CharField(max_length=5, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "tblbooking"


class Enquiry(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    mobile_number = models.CharField(max_length=10)
    subject = models.CharField(max_length=100)
    description = models.TextField()
    posting_date = models.DateTimeField(auto_now_add=True)
    status = models.IntegerField(default=0)  # 0=unread, 1=read

    class Meta:
        db_table = "tblenquiry"
        
    def __str__(self):
        return f"{self.full_name} - {self.subject}"


class Issue(models.Model):
    user_email = models.CharField(max_length=100)
    issue = models.CharField(max_length=100)
    description = models.TextField()
    posting_date = models.DateTimeField(auto_now_add=True)
    admin_remark = models.TextField(blank=True, null=True)
    admin_remark_date = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = "tblissues"


class Page(models.Model):
    type = models.CharField(max_length=255, unique=True)  # 'aboutus', 'contact', 'privacy'
    detail = models.TextField()

    class Meta:
        db_table = "tblpages"
        
    def __str__(self):
        return self.type


class SiteUser(models.Model):
    full_name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=10)
    email = models.EmailField(max_length=70, unique=True)
    password = models.CharField(max_length=100)  # Note: In production, use Django's User model
    reg_date = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "tblusers"
        
    def __str__(self):
        return self.email
    
    


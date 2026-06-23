import os
import django
from django.conf import settings

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travell_bliss_site.settings')
django.setup()

from core.models import Page, TourPackage

def seed():
    print("Seeding database...")

    # Seed Pages
    pages = [
        {
            "type": "privacy",
            "detail": '<div style="text-align: justify;"><span style="color: rgb(0, 0, 0); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 14px;">Welcome to Travell Bliss Tourism, we both accuse and consider most deserving of just hatred those who, soothed and corrupted by the allurements of present pleasures, blinded by greed, do not foresee what pains and annoyances they will be spared, and are in a similar fault who abandon their duties through the softness of mind, that is, the flight from labors and pains. And the distinction between these things is indeed easy and ready. For in free time, when the option of choosing is free for us and when nothing prevents us from doing what pleases us most, all pleasure is to be embraced, all pain is to be repelled. But at certain times, either due to duties or the necessities of life, it will often happen that both pleasures are to be rejected and annoyances are not to be refused. Therefore, the wise man is bound by the choice of these things, so that either by rejecting greater pleasures he may obtain others, or by enduring more severe pains he may repel</span></div>'
        },
        {
            "type": "aboutus",
            "detail": '																																																		<div><span style="color: rgb(0, 0, 0); font-family: Georgia; font-size: 15px; text-align: justify; font-weight: bold;">Welcome to Travell Bliss Tourism !!!</span></div><span style="font-family: &quot;courier new&quot;;"><span style="color: black; font-size: 15px; text-align: justify;">Since then, our courteous and committed team members have always ensured a pleasant and enjoyable tour for the clients. This arduous effort has enabled Travell Bliss to be recognized as a dependable Travel Solutions provider with three offices in Rajkot.</span><span style="color: black; font-size: 15px;">&nbsp;We have got packages to suit the discerning traveler\'s budget and savor. Book your dream vacation online. Supported quality and proposals of our travel consultants, we have a tendency to welcome you to decide on from holidays packages and customize them according to your plan.</span></span>'
        },
        {
            "type": "contact",
            "detail": '																																								<span style="color: rgb(0, 0, 0); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 14px; text-align: justify;"><span style="font-weight: bold;">Address :</span>Travell Bliss Tourism, Palace road, Rajkot</span>\r\n										<div><span style="color: rgb(0, 0, 0); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 14px; text-align: justify;"><span style="font-weight: bold;">Contact No.:</span> 9879125298</span></div><div><span style="color: rgb(0, 0, 0); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 14px; text-align: justify;"><span style="font-weight: bold;">Email :</span> travellbliss@gmail.com</span></div>'
        }
    ]

    for p in pages:
        obj, created = Page.objects.update_or_create(type=p["type"], defaults={"detail": p["detail"]})
        if created:
            print(f"Created Page: {p['type']}")
        else:
            print(f"Updated Page: {p['type']}")

    # Real Packages from SQL Dump
    # First, clear existing packages to remove dummy data with broken images
    print("Clearing existing packages...")
    TourPackage.objects.all().delete()
    
    packages = [
            {
                "name": "Swiss Paris Delight Premium 2020 (Group Package)",
                "package_type": "Group Package",
                "location": "Paris and Switzerland",
                "price": 60000,
                "features": "Round trip Economy class airfare, Airport taxes, Accommodation, Breakfasts, Indian dinners",
                "details": "Pick this holiday for a relaxing vacation in Paris and Switzerland. Your tour embarks from Paris. Enjoy an excursion to popular attractions like the iconic Eiffel Tower. After experiencing the beautiful city, you will drive past mustard fields through Burgundy to reach Switzerland.",
                "image": "1581490262_2_1.jpg"
            },
            {
                "name": "Soulmate Special Bali - 7 Nights",
                "package_type": "Couple Package",
                "location": "Indonesia(Bali)",
                "price": 80000,
                "features": "Free Pickup and drop facility, Free Wi-fi , Free professional guide",
                "details": "Airport transfers by private car | Popular Sightseeing included | Suitable for Couple and budget travelers",
                "image": "1583140977_5_11.jpg"
            },
            {
                "name": "Kerala - A Lovers Paradise - Value Added",
                "package_type": "Family Package",
                "location": "Kerala",
                "price": 100000,
                "features": "Free Wi-fi, Free pick up and drop facility,",
                "details": "Visit Matupetty Dam, tea plantation and a spice garden | View sunset in Kanyakumari | AC Car at disposal for 2hrs extra (once per city)",
                "image": "images (2).jpg"
            },
            {
                "name": "Short Trip To Dubai",
                "package_type": "Family",
                "location": "Dubai",
                "price": 70000,
                "features": "Free pick up and drop facility, Free Wi-fi, Free breakfast",
                "details": "A Holiday Package for the entire family.",
                "image": "unnamed.jpg"
            },
            {
                "name": "Gangtok & Darjeeling Holiday (Without Flights)",
                "package_type": "Family Package",
                "location": "Sikkim",
                "price": 40000,
                "features": "Free Wi-fi, Free pickup and drop facility",
                "details": "Ideal tour for Family | Sightseeing in Gangtok and Darjeeling | Full day excursion to idyllic Changu Lake | Visit to Ghoom Monastery",
                "image": "1540382781_shutterstock_661867435.jpg.jpg"
            }
        ]

    for p in packages:
        # Check if image exists before adding
        obj, created = TourPackage.objects.get_or_create(name=p["name"], defaults=p)
        if created:
            print(f"Created Package: {p['name']}")
        else:
            print(f"Package already exists: {p['name']}")
    
    print("Seeding Users and Issues...")
    from django.contrib.auth.models import User
    from datetime import datetime
    import pytz 

    # Users from SQL
    users_data = [
        {"email": "test@gmail.com", "name": "pinal patel", "mobile": "9876543210"},
        {"email": "final@gmail.com", "name": "drashti", "mobile": "8746532018"},
        {"email": "ayu12@gmail.com", "name": "ayushi", "mobile": "7890654321"},
        {"email": "pnl@gmail.com", "name": "pinal patel", "mobile": "8780896191"},
    ]

    for u in users_data:
        if not User.objects.filter(username=u["email"]).exists():
            user = User.objects.create_user(username=u["email"], email=u["email"], password="Test@123")
            user.first_name = u["name"]
            user.save()
            print(f"Created User: {u['email']}")
        else:
             print(f"User already exists: {u['email']}")

    from core.models import Issue # Import Issue model inside function or at top
    
    # Issues from SQL
    Issue.objects.all().delete() # Clear existing issues
    
    def parse_dt(dt_str):
        if not dt_str: return None
        try:
            dt = datetime.strptime(dt_str, "%Y-%m-%d %H:%M:%S")
            return pytz.utc.localize(dt)
        except ValueError:
            return None

    issues_data = [
        {"user_email": "test@gmail.com", "issue": "Refund", "description": "I want my refund", "posting_date": "2024-01-25 06:56:29", "admin_remark": None, "admin_remark_date": "2024-01-30 05:20:14"},
        {"user_email": "test@gmail.com", "issue": "Other", "description": "Test Sample", "posting_date": "2024-01-31 05:24:40", "admin_remark": None, "admin_remark_date": None},
        {"user_email": "pnl@gmail.com", "issue": "Refund", "description": "want my refund as soon as posible", "posting_date": "2025-10-11 11:49:18", "admin_remark": "we will inform you very soon", "admin_remark_date": "2025-10-11 11:50:03"}
    ]

    for i in issues_data:
        Issue.objects.create(
            user_email=i["user_email"],
            issue=i["issue"],
            description=i["description"],
            posting_date=parse_dt(i["posting_date"]),
            admin_remark=i["admin_remark"],
            admin_remark_date=parse_dt(i["admin_remark_date"])
        )
    print("Issues seeded.")

    from core.models import Enquiry
    # Enquiries from SQL
    Enquiry.objects.all().delete()
    enquiries_data = [
        {
            "full_name": "drashti",
            "email": "final@gmail.com",
            "mobile_number": "8745296402",
            "subject": "booking",
            "description": "can't book my slot",
            "posting_date": "2025-08-31 09:24:37",
            "status": 0 # NULL in SQL, usually 0/1 in logic.
        }
    ]
    
    for e in enquiries_data:
        Enquiry.objects.create(
            full_name=e["full_name"],
            email=e["email"],
            mobile_number=e["mobile_number"],
            subject=e["subject"],
            description=e["description"],
            posting_date=parse_dt(e["posting_date"]),
            status=e["status"]
        )
    print("Enquiries seeded.")
    print("Seeding complete.")

if __name__ == "__main__":
    seed()

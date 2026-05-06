from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from models import User, Student


class Command(BaseCommand):
    help = 'Populate the database with initial data'

    def handle(self, *args, **options):
        # Admin
        User.objects.get_or_create(username='admin', defaults={'password': make_password('1234'), 'role': 'admin'})

        # Students
        students = [
            ("STU001","Arun Kumar","10","A","Ramesh","9876543210","parent1@gmail.com"),
            ("STU002","Ravi Sharma","10","A","Suresh","9876543211","parent2@gmail.com"),
            ("STU003","Karthik Iyer","10","B","Mani","9876543212","parent3@gmail.com"),
            ("STU004","Vijay Kumar","10","B","Raju","9876543213","parent4@gmail.com"),
            ("STU005","Ajith Singh","10","C","Mohan","9876543214","parent5@gmail.com"),
            ("STU006","Rahul Verma","9","A","Sanjay","9876543215","parent6@gmail.com"),
            ("STU007","Deepak Patel","9","A","Mahesh","9876543216","parent7@gmail.com"),
            ("STU008","Manoj Nair","9","B","Suresh","9876543217","parent8@gmail.com"),
            ("STU009","Santhosh Das","9","B","Kannan","9876543218","parent9@gmail.com"),
            ("STU010","Praveen Gupta","9","C","Ravi","9876543219","parent10@gmail.com"),
            ("STU011","Dinesh Reddy","8","A","Naresh","9876543220","parent11@gmail.com"),
            ("STU012","Gokul Singh","8","A","Bharath","9876543221","parent12@gmail.com"),
            ("STU013","Naveen Kumar","8","B","Raghav","9876543222","parent13@gmail.com"),
            ("STU014","Surya Iyer","8","B","Sundar","9876543223","parent14@gmail.com"),
            ("STU015","Hari Sharma","8","C","Ganesh","9876543224","parent15@gmail.com"),
            ("STU016","Vignesh Patel","7","A","Kumar","9876543225","parent16@gmail.com"),
            ("STU017","Ashwin Das","7","A","Prakash","9876543226","parent17@gmail.com"),
            ("STU018","Lokesh Nair","7","B","Suresh","9876543227","parent18@gmail.com"),
            ("STU019","Balaji Gupta","7","B","Mohan","9876543228","parent19@gmail.com"),
            ("STU020","Saravanan Reddy","7","C","Ravi","9876543229","parent20@gmail.com")
        ]

        for s in students:
            Student.objects.get_or_create(student_id=s[0], defaults={
                'name': s[1],
                'student_class': s[2],
                'section': s[3],
                'parent_name': s[4],
                'phone': s[5],
                'email': s[6]
            })

        self.stdout.write(self.style.SUCCESS('Database populated successfully'))
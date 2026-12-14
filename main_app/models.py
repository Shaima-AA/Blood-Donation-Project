from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.contrib.auth import get_user_model

# Create your models here.

Blood_Types = [
        ("A+", "A+"), ("A-", "A-"), ("B+", "B+"), ("B-", "B-"),
    ("AB+", "AB+"), ("AB-", "AB-"), ("O+", "O+"), ("O-", "O-"),
]

Urgency = [
     ("normal", "Normal"),
    ("urgent", "Urgent"),
    ("critical", "Critical"),
]

Status = [
    ("pending", "Pending"),
    ("approved", "Approved"),
    ("rejected", "Rejected"),
    ("completed", "Completed"),
]
class Announcement (models.Model):
    title= models.CharField(max_length=80 , null= True)
    description = models.CharField(models.TextField())
    bloodType = models.CharField (max_length=3 , choices= Blood_Types)
    urgency = models.CharField(max_length=10 , choices= Urgency , default='normal')
    date = models.DateField()
    isOpen = models.BooleanField()
    created_by = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='announcements_created')

    def __str__(self):
        return self.title
    
    class Meta:
        db_table = 'announcements'
        ordering = ['date']



class DonationRequest (models.Model):
    announcement = models.ForeignKey(Announcement, on_delete=models.CASCADE, related_name='requests')
    donor = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='donation_requests')
    blood_type = models.CharField(max_length=3, choices= Blood_Types)
    donation_date = models.DateField()
    message = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=Status, default="pending")

    def __str__(self):
        return f'{self.donor} -> {self.announcement}'

    class Meta:
        db_table = 'donation_requests'
        unique_together = ('announcement', 'donor')
from django.db import models

# Create your models here.
class Task(models.Model):
    STATUS_CHOICES=(
        ('pending','Pending'),('completed','Completed'),)
    PRIORITY_CHOICES=(
        ('low','Low'),('medium','Medium'),('high','High'),)
    title=models.CharField(max_length=200)
    description=models.TextField()
    due_date=models.DateField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending')
    priority=models.CharField(max_length=20,choices=PRIORITY_CHOICES,default='medium')

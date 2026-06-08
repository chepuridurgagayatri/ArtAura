from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    
    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Product(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='paintings/')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    is_frame = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# NEW: Table for Student Session Bookings
class Booking(models.Model):
    student_name = models.CharField(max_length=100)
    email = models.EmailField()
    session_date = models.DateField()
    topic = models.CharField(max_length=200, help_text="e.g., Oil Painting Basics")
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.topic}"
from django.db import models

class Emp(models.Model):
    name = models.CharField(max_length=100)
    emp_id = models.CharField(max_length=10, unique=True)
    phone = models.CharField(max_length=15)
    address = models.CharField(max_length=255)
    working = models.BooleanField(default=True)
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class Testimonial(models.Model):
    name = models.CharField(max_length=200)
    testimonial = models.TextField()
    picture = models.ImageField(upload_to="testimonials/")
    rating = models.IntegerField()

    def __str__(self):
        return self.testimonial


# New model for feedback
class Feedback(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    feedback = models.TextField()

    def __str__(self):
        return f"{self.name} - {self.email}"

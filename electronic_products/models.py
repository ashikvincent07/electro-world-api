from django.db import models
from django.contrib.auth.models import User

class ElectronicProduct(models.Model):

    CATEGORY_CHOICES = (
        ('SMARTPHONE', 'Smartphone'),
        ('LAPTOP', 'Laptop'),
        ('AUDIO', 'Audio & Headphones'),
        ('TELEVISION', 'Television'),
        ('WEARABLE', 'Wearables'),
        ('CAMERA', 'Cameras'),
        ('ACCESSORY', 'Accessories'),
        ('HOME_APPLIANCE', 'Home Appliances'),
    )

    model_name = models.CharField(max_length=255)

    brand = models.CharField(max_length=255)

    category = models.CharField(max_length=255, choices=CATEGORY_CHOICES)

    stock_quantity = models.PositiveIntegerField()

    price = models.DecimalField(max_digits=10, decimal_places=2)

    warranty_period = models.PositiveIntegerField()

    release_date = models.DateField()

    power_consumption = models.CharField(max_length=50)

    dimensions = models.CharField(max_length=50, help_text="(L x W x H)")

    weight = models.DecimalField(max_digits=6, decimal_places=2, help_text="in Kg")

    specifications = models.JSONField(help_text="eg : RAM, Battery, Screen size")

    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.model_name


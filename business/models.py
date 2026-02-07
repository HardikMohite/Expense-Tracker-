from django.db import models
from django.contrib.auth.models import User


class Business(models.Model):
    """Business model linked to user for multi-tenancy"""
    
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='businesses',
        help_text="Owner of this business"
    )
    
    business_name = models.CharField(
        max_length=150,
        default="Unnamed Business"
    )

    owner_name = models.CharField(
        max_length=100,
        default="Unknown Owner"
    )

    business_type = models.CharField(
        max_length=100,
        default="General"
    )

    address = models.TextField(
        default="Not Provided"
    )

    contact_number = models.CharField(
        max_length=15,
        default="0000000000"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    
    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.business_name} ({self.user.username})"

    class Meta:
        verbose_name_plural = "Businesses"
        ordering = ["-created_at"]
from django.db import models
from business.models import Business


class Income(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name='incomes')
    date = models.DateField()
    source = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.source} - {self.amount}"

    class Meta:
        ordering = ['-date']
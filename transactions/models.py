from django.db import models

class Transaction(models.Model):
    card_number = models.CharField(max_length=16)
    amount = models.FloatField()
    category = models.CharField(max_length=50)
    cashback = models.FloatField(default=0)
    is_fraud = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.card_number} - {self.amount}"
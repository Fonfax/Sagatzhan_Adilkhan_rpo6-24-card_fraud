from django.core.management.base import BaseCommand
from transactions.models import Transaction
import random

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        Transaction.objects.all().delete()

        categories = ['Продукты', 'Техника', 'Одежда', 'Кафе']

        for _ in range(100):
            amount = random.randint(1000, 300000)

            Transaction.objects.create(
                card_number="4444333322221111",
                amount=amount,
                category=random.choice(categories),
                cashback=random.randint(50, 7000),
                is_fraud=amount > 150000
            )

        print("ДАННЫЕ СОЗДАНЫ")
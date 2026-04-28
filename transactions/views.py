from django.shortcuts import render
from .models import Transaction
import json

def dashboard(request):
    transactions = Transaction.objects.all().order_by('-created_at')

    total = transactions.count()
    fraud = transactions.filter(is_fraud=True).count()
    normal = total - fraud

    categories = {}
    for t in transactions:
        categories[t.category] = categories.get(t.category, 0) + t.cashback

    context = {
        'transactions': transactions,
        'total': total,
        'fraud': fraud,
        'normal': normal,
        'categories_json': json.dumps(list(categories.keys()), ensure_ascii=False),
        'cashbacks_json': json.dumps(list(categories.values())),
    }

    return render(request, 'dashboard.html', context)
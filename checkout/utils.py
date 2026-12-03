from django.db import transaction
from django.db.models import F
from .models import Order
from products.models import Product


@transaction.atomic
def confirm_order_payment(order_id):
    order = Order.objects.select_for_update().get(pk=order_id)

    if order.payment_status:
        return True

    for item in order.lineitems.all():
        updated = Product.objects.filter(
            pk=item.product_id,
            stock__gte=item.quantity
        ).update(stock=F('stock') - item.quantity)

        if not updated:
            raise ValueError("Insufficient stock")

    order.payment_status = True
    order.save(update_fields=['payment_status'])

    return True

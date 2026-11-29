import stripe

from django.conf import settings
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Order
from .utils import confirm_order_payment


@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    endpoint_secret = settings.STRIPE_WH_SECRET

    try:
        event = stripe.Webhook.construct_event(
            payload,
            sig_header,
            endpoint_secret
        )
    except (ValueError, stripe.error.SignatureVerificationError):
        return HttpResponse(status=400)

    if event['type'] == 'payment_intent.succeeded':
        payment_intent = event['data']['object']

        order = Order.objects.filter(
         stripe_payment_intent_id=payment_intent['id']
         ).first()

        if order and not order.payment_status:
            try:
                confirm_order_payment(order.id)
            except ValueError:
                return HttpResponse(
                    "Payment received, but stock is unavailable. "
                    "Please contact customer support. Do not pay again.",
                    status=409
                )

    return HttpResponse(status=200)

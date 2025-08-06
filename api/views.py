from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone
from .models import Coupon
from .serializers import CouponSerializer

class CouponViewSet(viewsets.ModelViewSet):
    queryset = Coupon.objects.all()
    serializer_class = CouponSerializer




@api_view(['POST'])
def applicable_coupons(request):
    cart = request.data.get('cart', {})
    items = cart.get('items', [])
    total = sum(item['price'] * item['quantity'] for item in items)
    applicable = []

    for coupon in Coupon.objects.filter(is_active=True, valid_from__lte=timezone.now(), valid_to__gte=timezone.now()):
        detail = coupon.details
        if coupon.type == 'cart-wise' and total >= detail.get('threshold', 0):
            discount = (total * detail.get('discount', 0)) / 100
            applicable.append({'coupon_id': coupon.id, 'type': coupon.type, 'discount': discount})

        elif coupon.type == 'product-wise':
            for item in items:
                if item['product_id'] == detail.get('product_id'):
                    discount = (item['price'] * item['quantity']) * detail.get('discount', 0) / 100
                    applicable.append({'coupon_id': coupon.id, 'type': coupon.type, 'discount': discount})

        elif coupon.type == 'bxgy':
            buy_map = {p['product_id']: p['quantity'] for p in detail.get('buy_products', [])}
            get_map = {p['product_id']: p['quantity'] for p in detail.get('get_products', [])}
            cart_map = {item['product_id']: item['quantity'] for item in items}

            min_repeats = min([
                cart_map.get(pid, 0) // qty for pid, qty in buy_map.items()
            ]) if buy_map else 0
            limit = detail.get('repition_limit', 1)
            actual_repeats = min(min_repeats, limit)

            if actual_repeats > 0:
                free_total = 0
                for pid, qty in get_map.items():
                    free_qty = min(actual_repeats * qty, cart_map.get(pid, 0))
                    price = next((item['price'] for item in items if item['product_id'] == pid), 0)
                    free_total += price * free_qty
                if free_total > 0:
                    applicable.append({'coupon_id': coupon.id, 'type': coupon.type, 'discount': free_total})

    return Response({"applicable_coupons": applicable})

@api_view(['POST'])
def apply_coupon(request, id):
    try:
        coupon = Coupon.objects.get(id=id, is_active=True)
    except Coupon.DoesNotExist:
        return Response({'error': 'Coupon not found'}, status=404)

    cart = request.data.get('cart', {})
    items = cart.get('items', [])
    total_discount = 0
    updated_items = []

    if coupon.type == 'cart-wise':
        total_price = sum(item['price'] * item['quantity'] for item in items)
        if total_price >= coupon.details.get('threshold', 0):
            total_discount = total_price * coupon.details.get('discount', 0) / 100

    elif coupon.type == 'product-wise':
        for item in items:
            if item['product_id'] == coupon.details.get('product_id'):
                discount = item['price'] * item['quantity'] * coupon.details.get('discount', 0) / 100
                total_discount += discount

    elif coupon.type == 'bxgy':
        buy_map = {p['product_id']: p['quantity'] for p in coupon.details.get('buy_products', [])}
        get_map = {p['product_id']: p['quantity'] for p in coupon.details.get('get_products', [])}
        cart_map = {item['product_id']: item['quantity'] for item in items}

        min_repeats = min([
            cart_map.get(pid, 0) // qty for pid, qty in buy_map.items()
        ]) if buy_map else 0
        limit = coupon.details.get('repition_limit', 1)
        actual_repeats = min(min_repeats, limit)

        for item in items:
            total_discount_per_item = 0
            if item['product_id'] in get_map:
                free_qty = min(actual_repeats * get_map[item['product_id']], item['quantity'])
                total_discount_per_item = free_qty * item['price']
                total_discount += total_discount_per_item

            updated_items.append({
                'product_id': item['product_id'],
                'quantity': item['quantity'],
                'price': item['price'],
                'total_discount': total_discount_per_item
            })
    else:
        updated_items = [
            {
                'product_id': item['product_id'],
                'quantity': item['quantity'],
                'price': item['price'],
                'total_discount': 0
            } for item in items
        ]

    total_price = sum(item['price'] * item['quantity'] for item in items)
    final_price = total_price - total_discount

    return Response({
        'updated_cart': {
            'items': updated_items,
            'total_price': total_price,
            'total_discount': total_discount,
            'final_price': final_price
        }
    })


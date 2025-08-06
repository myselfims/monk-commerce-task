from django.db import models
from django.db.models import JSONField

COUPON_TYPES = (
    ('cart-wise', 'Cart Wise'),
    ('product-wise', 'Product Wise'),
    ('bxgy', 'Buy X Get Y'),
)

class Coupon(models.Model):
    type = models.CharField(max_length=20, choices=COUPON_TYPES)
    details = JSONField()
    is_active = models.BooleanField(default=True)
    valid_from = models.DateTimeField()
    valid_to = models.DateTimeField()

    def __str__(self):
        return f"{self.type} Coupon"
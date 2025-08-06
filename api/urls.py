from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CouponViewSet, applicable_coupons, apply_coupon

router = DefaultRouter()
router.register('coupons', CouponViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('applicable-coupons/', applicable_coupons),
    path('apply-coupon/<int:id>/', apply_coupon),
]

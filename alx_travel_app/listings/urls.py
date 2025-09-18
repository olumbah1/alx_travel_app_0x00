from django.urls import path, include
from rest_framework import routers
from .views import CustomUserViewSet, ListingViewSet, BookingViewSet, ReviewViewSet

router = routers.DefaultRouter()
router.register(r'user', CustomUserViewSet),
router.register(r'listing', ListingViewSet),
router.register(r'booking', BookingViewSet),
router.register(r'review', ReviewViewSet)


urlpatterns = [
    path('', include(router.urls))
]
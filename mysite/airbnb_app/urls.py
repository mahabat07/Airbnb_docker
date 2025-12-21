from .views import (CityAPIView , UserProfileListAPIView ,
                    UserProfileDetailAPIView  , RulesViewSet , PropertyListAPIView ,PropertyDetailAPIView ,
                    BookingViewSet , ReviewViewSet,RegisterView , LoginView ,LogoutView )
from rest_framework import routers
from django.urls import path , include


router = routers.SimpleRouter()
router.register(r'rules',RulesViewSet)
router.register(r'booking',BookingViewSet)
router.register(r'review',ReviewViewSet)

urlpatterns = [
    path('',include(router.urls)),
    path('users/',UserProfileListAPIView.as_view(), name='user_list'),
    path('users/<int:pk>/',UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('city/',CityAPIView.as_view() , name='city'),
    path('property/',PropertyListAPIView.as_view(), name= 'property_list'),
    path('property/<int:pk>/',PropertyDetailAPIView.as_view(), name= 'property_detail'),
    path('register/',RegisterView.as_view() , name= 'register'),
    path('login/',LoginView.as_view() , name='login'),
    path('logout/',LogoutView.as_view() , name='logout')
]
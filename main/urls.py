from django.urls import path
from .views import LandingPageAPIView, CourseApplicationCreateAPIView

urlpatterns = [
    path('landing/', LandingPageAPIView.as_view(), name='landing'),
    path('apply/', CourseApplicationCreateAPIView.as_view(), name='apply'),
]
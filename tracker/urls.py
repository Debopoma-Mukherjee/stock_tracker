from django.urls import path
from tracker.views import *

urlpatterns = [
    path("", home, name="home"),
]

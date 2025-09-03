from django.urls import path
from .views import index, house_info

urlpatterns = [
    path("index/", index, name="index"),
    path("", index, name="index"),
    path("houses/<int:pk>/", house_info, name="house_info")
]
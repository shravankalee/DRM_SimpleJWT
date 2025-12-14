from django.contrib import admin
from django.urls import path

from app1 import views

urlpatterns = [
    path('list', views.ProductListAPIView.as_view(), name='list'),
    path('add', views.ProductCreateAPIView.as_view(), name='create'),
    path('detail/<int:pk>', views.ProductDetailAPIView.as_view(), name='detail'),
    path('update/<int:pk>', views.ProductUpdateAPIView.as_view(), name='update'),
    path('delete/<int:pk>', views.ProductDestroyAPIView.as_view(), name='delete'),
]
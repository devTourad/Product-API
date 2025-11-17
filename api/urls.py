from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter

urlpatterns = [
    path("register/", views.RegisterView.as_view(), name="register"),
    path('products/', views.ProductListCreateAPIView.as_view()),
    path('products/info/', views.ProductInfoAPIView.as_view()),
    path('products/<int:product_id>/', views.ProductDetailAPIView.as_view()),
    path('orders/', views.OrderListAPIView.as_view()),
    path('user-orders/', views.UserOrderListAPIView.as_view()),
]


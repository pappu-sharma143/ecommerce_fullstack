from django.urls import path
from .views import (
    RequestOTPView,
    VerifyOTPView,
    ProductListCreateView,
    ProductDetailView,
    MostBoughtProductsView,
    CartListCreateView,
    CartItemUpdateDeleteView,
    OrderCreateView,
    OrderListView,
    OrderCancelView
)

urlpatterns = [
    # Auth
    path('auth/request-otp/', RequestOTPView.as_view(), name='request-otp'),
    path('auth/verify-otp/', VerifyOTPView.as_view(), name='verify-otp'),

    # Products
    path('products/', ProductListCreateView.as_view(), name='product-list-create'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
    path('products/most-bought/', MostBoughtProductsView.as_view(), name='most-bought-products'),

    # Cart
    path('cart/', CartListCreateView.as_view(), name='cart-list-create'),
    path('cart/<int:pk>/', CartItemUpdateDeleteView.as_view(), name='cart-update-delete'),

    # Orders
    path('orders/', OrderListView.as_view(), name='order-list'),
    path('orders/create/', OrderCreateView.as_view(), name='order-create'),
    path('orders/<int:pk>/cancel/', OrderCancelView.as_view(), name='order-cancel'),
]

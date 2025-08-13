from rest_framework import serializers
from .models import User, Product, CartItem, Order

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'mobile', 'full_name']

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(write_only=True, source='product', queryset=Product.objects.all())

    class Meta:
        model = CartItem
        fields = ['id', 'user', 'product', 'product_id', 'quantity']
        read_only_fields = ['user', 'product']

class OrderSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(write_only=True, source='product', queryset=Product.objects.all())

    class Meta:
        model = Order
        fields = ['id', 'user', 'product', 'product_id', 'price', 'quantity', 'payment_mode', 'created_at', 'cancelled']
        read_only_fields = ['user', 'price', 'created_at', 'cancelled']

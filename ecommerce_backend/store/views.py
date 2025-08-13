from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics, permissions
from rest_framework.permissions import AllowAny
from django.utils import timezone
from django.core.cache import cache
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User, Product, CartItem, Order
from .serializers import UserSerializer, ProductSerializer, CartItemSerializer, OrderSerializer
import random

class RequestOTPView(APIView):
    authentication_classes = []  # Disable auth for this view
    permission_classes = [AllowAny]

    def post(self, request):
        mobile = request.data.get("mobile")
        if not mobile:
            return Response({"error": "Mobile number is required"}, status=status.HTTP_400_BAD_REQUEST)

        # Generate random 6-digit OTP
        otp = str(random.randint(100000, 999999))

        # Store OTP in cache for 5 minutes
        cache.set(f"otp_{mobile}", otp, timeout=300)

        
        # print otp on backend console screen 
        print(f"otp for {mobile} is :{otp}")
        
        # For development, return OTP directly (in prod, send via SMS API)
        return Response({"mobile": mobile, "otp": otp}, status=status.HTTP_200_OK)


class VerifyOTPView(APIView):
    authentication_classes = []  # Disable auth for this view
    permission_classes = [AllowAny]

    def post(self, request):
        mobile = request.data.get("mobile")
        otp = request.data.get("otp")

        # Retrieve OTP from cache
        cached_otp = cache.get(f"otp_{mobile}")
        if cached_otp is None:
            return Response({"error": "OTP expired or not found"}, status=status.HTTP_400_BAD_REQUEST)

        if otp != cached_otp:
            return Response({"error": "Invalid OTP"}, status=status.HTTP_400_BAD_REQUEST)

        # OTP valid — get or create user
        user, created = User.objects.get_or_create(mobile=mobile)

        # Generate JWT tokens
        refresh = RefreshToken.for_user(user)

        return Response({
            "user": {
                "id": user.id,
                "mobile": user.mobile,
                "full_name": user.full_name
            },
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        }, status=status.HTTP_200_OK)


# -------- PRODUCTS --------
class ProductListCreateView(generics.ListCreateAPIView):
    """
    GET: List all products with filters
    POST: Create a new product (admin only)
    """
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [permissions.IsAdminUser()]  # only admin can create
        return [permissions.AllowAny()]

    def get_queryset(self):
        qs = Product.objects.all()
        category = self.request.query_params.get("category")
        sold = self.request.query_params.get("sold")
        min_price = self.request.query_params.get("min_price")
        max_price = self.request.query_params.get("max_price")
        search = self.request.query_params.get("search")

        if category:
            qs = qs.filter(category__iexact=category)
        if sold is not None:
            qs = qs.filter(sold=sold.lower() in ["true", "1"])
        if min_price:
            qs = qs.filter(price__gte=float(min_price))
        if max_price:
            qs = qs.filter(price__lte=float(max_price))
        if search:
            qs = qs.filter(title__icontains=search)
        return qs


class ProductDetailView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]


class MostBoughtProductsView(generics.ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        return Product.objects.order_by("-total_bought")[:10]



# -------- CART --------
class CartListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        items = CartItem.objects.filter(user=request.user)
        return Response(CartItemSerializer(items, many=True).data)

    def post(self, request):
        product_id = request.data.get("product_id")
        qty = int(request.data.get("quantity", 1))
        product = Product.objects.get(id=product_id)
        item, created = CartItem.objects.get_or_create(user=request.user, product=product)
        if not created:
            item.quantity += qty
        else:
            item.quantity = qty
        item.save()
        return Response(CartItemSerializer(item).data, status=201)

class CartItemUpdateDeleteView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        qty = int(request.data.get("quantity", 1))
        item = CartItem.objects.get(pk=pk, user=request.user)
        if qty <= 0:
            item.delete()
            return Response({"detail": "deleted"})
        item.quantity = qty
        item.save()
        return Response(CartItemSerializer(item).data)

    def delete(self, request, pk):
        CartItem.objects.get(pk=pk, user=request.user).delete()
        return Response({"detail": "deleted"})




# -------- ORDERS --------
class OrderCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        items = request.data.get("items", [])
        created_orders = []
        for it in items:
            product = Product.objects.get(id=it["product_id"])
            qty = int(it.get("quantity", 1))
            order = Order.objects.create(
                user=request.user,
                product=product,
                price=product.price,
                quantity=qty,
                payment_mode=request.data.get("payment_mode", "COD")
            )
            product.total_bought += qty
            product.sold = True
            product.date_of_sale = timezone.localdate()
            product.save()
            CartItem.objects.filter(user=request.user, product=product).delete()
            created_orders.append(order)
        return Response(OrderSerializer(created_orders, many=True).data, status=201)

class OrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by("-created_at")

class OrderCancelView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        order = Order.objects.get(pk=pk, user=request.user)
        if order.cancelled:
            return Response({"detail": "already cancelled"}, status=400)
        order.cancelled = True
        order.cancelled_at = timezone.now()
        order.save()
        order.product.total_bought = max(0, order.product.total_bought - order.quantity)
        order.product.save()
        return Response({"detail": "cancelled"})





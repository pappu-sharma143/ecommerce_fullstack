<template>
  <div class="cart-container">
    <h1>Your Shopping Cart</h1>
    <div v-if="cartStore.loading">Loading cart...</div>
    <div v-else-if="cartStore.error" class="error">{{ cartStore.error }}</div>
    <div v-else-if="cartStore.items.length === 0">
      <p>Your cart is empty. <router-link to="/products">Start shopping!</router-link></p>
    </div>
    <div v-else>
      <div class="cart-items">
        <div v-for="item in cartStore.items" :key="item.id" class="cart-item">
          <img :src="item.product.image_url || 'https://via.placeholder.com/100'" :alt="item.product.title" class="item-image" />
          <div class="item-details">
            <h3>{{ item.product.title }}</h3>
            <p>Price: \${{ item.product.price.toFixed(2) }}</p>
            <div class="quantity-control">
              <button @click="updateQuantity(item.id, item.quantity - 1)" :disabled="item.quantity <= 1">-</button>
              <span>{{ item.quantity }}</span>
              <button @click="updateQuantity(item.id, item.quantity + 1)">+</button>
            </div>
            <button @click="removeItem(item.id)" class="remove-button">Remove</button>
          </div>
          <div class="item-total">
            \${{ (item.product.price * item.quantity).toFixed(2) }}
          </div>
        </div>
      </div>
      <div class="cart-summary">
        <p>Total Items: {{ cartStore.totalItems }}</p>
        <p class="total-price">Total Price: \${{ cartStore.totalPrice.toFixed(2) }}</p>
        <div class="payment-mode-selection">
          <label for="paymentMode">Payment Mode:</label>
          <select id="paymentMode" v-model="paymentMode">
            <option value="COD">Cash on Delivery</option>
            <option value="ONLINE">Online (Not implemented)</option>
          </select>
        </div>
        <button @click="checkout" class="checkout-button">Proceed to Checkout</button>
        <p v-if="checkoutError" class="error">{{ checkoutError }}</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';
import { useCartStore } from '@/stores/cart';
import { useOrderStore } from '@/stores/order';
import { useRouter } from 'vue-router';

const cartStore = useCartStore();
const orderStore = useOrderStore();
const router = useRouter();
const paymentMode = ref('COD');
const checkoutError = ref(null);

onMounted(() => {
  cartStore.fetchCartItems();
});

const updateQuantity = async (itemId, newQuantity) => {
  try {
    await cartStore.updateItemQuantity(itemId, newQuantity);
  } catch (err) {
    alert('Failed to update quantity.');
  }
};

const removeItem = async (itemId) => {
  try {
    await cartStore.removeItem(itemId);
  } catch (err) {
    alert('Failed to remove item.');
  }
};

const checkout = async () => {
  checkoutError.value = null;
  if (cartStore.items.length === 0) {
    checkoutError.value = 'Your cart is empty.';
    return;
  }

  const orderItems = cartStore.items.map(item => ({
    product_id: item.product.id,
    quantity: item.quantity,
  }));

  try {
    await orderStore.createOrder({
      items: orderItems,
      payment_mode: paymentMode.value,
    });
    cartStore.clearCart(); // Clear cart after successful order
    alert('Order placed successfully!');
    router.push('/orders');
  } catch (err) {
    checkoutError.value = 'Failed to place order. Please try again.';
    console.error('Checkout error:', err);
  }
};
</script>

<style scoped>
.cart-container {
  max-width: 900px;
  margin: 20px auto;
}
.cart-items {
  border: 1px solid #eee;
  border-radius: 8px;
  overflow: hidden;
  margin-bottom: 20px;
}
.cart-item {
  display: flex;
  align-items: center;
  padding: 15px;
  border-bottom: 1px solid #eee;
  background-color: white;
}
.cart-item:last-child {
  border-bottom: none;
}
.item-image {
  width: 80px;
  height: 80px;
  object-fit: contain;
  margin-right: 15px;
  border: 1px solid #f0f0f0;
  border-radius: 4px;
}
.item-details {
  flex-grow: 1;
}
.item-details h3 {
  margin: 0 0 5px 0;
  font-size: 1.2em;
}
.item-details p {
  margin: 0 0 10px 0;
  color: #555;
}
.quantity-control {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 10px;
}
.quantity-control button {
  width: 30px;
  height: 30px;
  padding: 0;
  font-size: 1.2em;
  background-color: #f0f0f0;
  color: #333;
  border: 1px solid #ccc;
  border-radius: 4px;
}
.quantity-control button:hover:not(:disabled) {
  background-color: #e0e0e0;
}
.quantity-control span {
  font-weight: bold;
  min-width: 20px;
  text-align: center;
}
.remove-button {
  background-color: #dc3545;
  padding: 5px 10px;
  font-size: 0.9em;
}
.remove-button:hover {
  background-color: #c82333;
}
.item-total {
  font-weight: bold;
  font-size: 1.3em;
  color: #007bff;
}
.cart-summary {
  background-color: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  text-align: right;
}
.cart-summary p {
  margin: 5px 0;
  font-size: 1.1em;
}
.total-price {
  font-size: 1.5em;
  font-weight: bold;
  color: #28a745;
  margin-top: 15px;
  margin-bottom: 20px;
}
.payment-mode-selection {
  margin-bottom: 20px;
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 10px;
}
.payment-mode-selection select {
  padding: 8px;
  border-radius: 5px;
  border: 1px solid #ccc;
}
.checkout-button {
  background-color: #007bff;
  padding: 12px 25px;
  font-size: 1.2em;
}
.checkout-button:hover {
  background-color: #0056b3;
}
</style>
<template>
  <div class="order-list-container">
    <h1>Your Orders</h1>
    <div v-if="orderStore.loading">Loading orders...</div>
    <div v-else-if="orderStore.error" class="error">{{ orderStore.error }}</div>
    <div v-else-if="orderStore.orders.length === 0">
      <p>You haven't placed any orders yet.</p>
    </div>
    <div v-else>
      <div v-for="order in orderStore.orders" :key="order.id" class="order-item">
        <div class="order-header">
          <h3>Order #{{ order.id }}</h3>
          <span :class="['status-tag', { 'cancelled': order.cancelled }]">
            {{ order.cancelled ? 'Cancelled' : 'Active' }}
          </span>
        </div>
        <div class="order-details">
          <p><strong>Product:</strong> {{ order.product?.title || 'N/A' }}</p>
          <p><strong>Quantity:</strong> {{ order.quantity }}</p>
          <p><strong>Total Price:</strong> \${{ order.price.toFixed(2) }}</p>
          <p><strong>Payment Mode:</strong> {{ order.payment_mode }}</p>
          <p><strong>Ordered On:</strong> {{ new Date(order.created_at).toLocaleString() }}</p>
          <p v-if="order.cancelled"><strong>Cancelled On:</strong> {{ new Date(order.cancelled_at).toLocaleString() }}</p>
        </div>
        <button v-if="!order.cancelled" @click="cancelOrder(order.id)" class="cancel-button">Cancel Order</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue';
import { useOrderStore } from '@/stores/order';

const orderStore = useOrderStore();

onMounted(() => {
  orderStore.fetchOrders();
});

const cancelOrder = async (orderId) => {
  if (confirm('Are you sure you want to cancel this order?')) {
    try {
      await orderStore.cancelOrder(orderId);
      alert('Order cancelled successfully!');
    } catch (err) {
      alert('Failed to cancel order.');
      console.error('Cancel order error:', err);
    }
  }
};
</script>

<style scoped>
.order-list-container {
  max-width: 800px;
  margin: 20px auto;
}
.order-item {
  background-color: white;
  border: 1px solid #eee;
  border-radius: 8px;
  padding: 20px;
  margin-bottom: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}
.order-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
  padding-bottom: 10px;
  border-bottom: 1px solid #f0f0f0;
}
.order-header h3 {
  margin: 0;
  font-size: 1.5em;
  color: #333;
}
.status-tag {
  padding: 5px 10px;
  border-radius: 5px;
  font-weight: bold;
  background-color: #28a745; /* Active */
  color: white;
}
.status-tag.cancelled {
  background-color: #6c757d; /* Grey for cancelled */
}
.order-details p {
  margin: 8px 0;
  color: #555;
}
.order-details strong {
  color: #333;
}
.cancel-button {
  background-color: #dc3545;
  margin-top: 15px;
  padding: 8px 15px;
  font-size: 0.95em;
}
.cancel-button:hover {
  background-color: #c82333;
}
</style>
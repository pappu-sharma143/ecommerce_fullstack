<template>
  <div class="product-detail-container" v-if="product">
    <img :src="product.image_url || 'https://via.placeholder.com/300'" :alt="product.title" class="detail-image" />
    <div class="details-content">
      <h1>{{ product.title }}</h1>
      <p class="price">\${{ product.price.toFixed(2) }}</p>
      <p class="description">{{ product.description }}</p>
      <p><strong>Category:</strong> {{ product.category }}</p>
      <p v-if="product.is_sale" class="sale-tag">On Sale!</p>
      <div class="add-to-cart-section">
        <label for="quantity">Quantity:</label>
        <input type="number" id="quantity" v-model.number="quantity" min="1" />
        <button @click="addToCart">Add to Cart</button>
      </div>
      <p v-if="message" class="message">{{ message }}</p>
      <p v-if="error" class="error">{{ error }}</p>
    </div>
  </div>
  <div v-else-if="loading">Loading product details...</div>
  <div v-else-if="errorFetching" class="error">{{ errorFetching }}</div>
  <div v-else>Product not found.</div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import { useRoute } from 'vue-router';
import api from '@/services/api';
import { useCartStore } from '@/stores/cart';

const product = ref(null);
const loading = ref(true);
const errorFetching = ref(null);
const quantity = ref(1);
const message = ref('');
const error = ref('');

const route = useRoute();
const cartStore = useCartStore();

const fetchProduct = async (id) => {
  loading.value = true;
  errorFetching.value = null;
  try {
    const response = await api.get(`/products/${id}/`);
    product.value = response.data;
  } catch (err) {
    errorFetching.value = 'Failed to fetch product details.';
    console.error(err);
  } finally {
    loading.value = false;
  }
};

const addToCart = async () => {
  message.value = '';
  error.value = '';
  if (!product.value) return;

  try {
    await cartStore.addItem({ product_id: product.value.id, quantity: quantity.value });
    message.value = `${quantity.value} x ${product.value.title} added to cart!`;
  } catch (err) {
    error.value = 'Failed to add to cart. Please log in.';
    console.error('Add to cart error:', err);
  }
};

onMounted(() => {
  fetchProduct(route.params.id);
});

watch(() => route.params.id, (newId) => {
  if (newId) {
    fetchProduct(newId);
  }
});
</script>

<style scoped>
.product-detail-container {
  display: flex;
  gap: 30px;
  align-items: flex-start;
}
.detail-image {
  width: 400px;
  height: 400px;
  object-fit: contain;
  border: 1px solid #eee;
  border-radius: 8px;
  padding: 10px;
}
.details-content {
  flex-grow: 1;
}
.details-content h1 {
  font-size: 2.5em;
  margin-top: 0;
  margin-bottom: 10px;
}
.price {
  font-size: 1.8em;
  font-weight: bold;
  color: #007bff;
  margin-bottom: 15px;
}
.description {
  line-height: 1.6;
  margin-bottom: 15px;
}
.sale-tag {
  background-color: #ffc107;
  color: #333;
  padding: 5px 10px;
  border-radius: 5px;
  display: inline-block;
  font-weight: bold;
  margin-bottom: 15px;
}
.add-to-cart-section {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-top: 20px;
}
.add-to-cart-section input {
  width: 80px;
  text-align: center;
}
.add-to-cart-section button {
  padding: 10px 20px;
  font-size: 1.1em;
  background-color: #28a745;
}
.add-to-cart-section button:hover {
  background-color: #218838;
}
</style>
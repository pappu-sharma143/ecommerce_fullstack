<template>
  <div class="product-list-container">
    <h1>Products</h1>
    <div class="filters">
      <!-- Add filter inputs here (category, min/max price, search) -->
      <input type="text" v-model="searchQuery" placeholder="Search products..." @input="fetchProducts" />
      <!-- More filters -->
    </div>
    <div v-if="loading">Loading products...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else class="product-grid">
      <ProductCard v-for="product in products" :key="product.id" :product="product" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api from '@/services/api';
import ProductCard from '@/components/ProductCard.vue';

const products = ref([]);
const loading = ref(true);
const error = ref(null);
const searchQuery = ref('');

const fetchProducts = async () => {
  loading.value = true;
  error.value = null;
  try {
    const params = {};
    if (searchQuery.value) {
      params.search = searchQuery.value;
    }
    // Add other filter params here
    const response = await api.get('/products/', { params });
    products.value = response.data;
  } catch (err) {
    error.value = 'Failed to fetch products.';
    console.error(err);
  } finally {
    loading.value = false;
  }
};

onMounted(fetchProducts);
</script>

<style scoped>
.product-list-container {
  padding: 20px;
}
.filters {
  margin-bottom: 20px;
}
.product-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 20px;
}
</style>
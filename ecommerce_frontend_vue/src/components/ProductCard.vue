
<template>
  
  <div class="card">
    <RouterLink :to="`/products/${product.id}`" class="body">
      <img :src="product.image_url || product.image || fallback" :alt="product.title || product.name" />
      <h3 class="title">{{ product.title || product.name }}</h3>
      <p class="price">₹{{ Number(product.price).toFixed(2) }}</p>
    </RouterLink>
    <button class="add" @click="addToCart">Add to Cart</button>
  </div>
</template>

<script setup>
import { defineProps } from 'vue';
import { useCartStore } from '@/stores/cart';

const props = defineProps({
  product: { type: Object, required: true }
});
const fallback = 'https://via.placeholder.com/400x300?text=Product';

const cart = useCartStore();

const cartStore = useCartStore();

const addToCart = async () => {
  try {
    await cartStore.addItem({ product_id: props.product.id, quantity: 1 });
    alert(`${props.product.title} added to cart!`); // Simple notification
  } catch (error) {
    alert('Failed to add to cart. Please log in.');
    console.error('Add to cart error:', error);
  }
};
</script>

<style scoped>
.card {
  display: flex;
  flex-direction: column;
  background: #fff;
  border: 1px solid #eee;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 14px rgba(0, 0, 0, .04);
  transition: transform .15s ease, box-shadow .15s ease;
}

.card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 22px rgba(0, 0, 0, .08);
}

.body {
  padding: 14px;
  text-decoration: none;
  color: inherit;
  display: block;
}

img {
  width: 100%;
  height: 180px;
  object-fit: contain;
  background: #fafafa;
  border-radius: 10px;
}

.title {
  margin: 10px 0 2px;
  font-size: 1rem;
  font-weight: 700;
  color: #222;
  min-height: 2.4em;
}

.price {
  color: #1a73e8;
  font-weight: 800;
  margin: 4px 0 8px;
}

.add {
  margin: 0 14px 14px;
  background: #2e7d32;
  color: #fff;
  border: none;
  border-radius: 8px;
  padding: .55rem .8rem;
  cursor: pointer;
  transition: background .2s, transform .05s;
}

.add:hover {
  background: #256a29;
}

.add:active {
  transform: translateY(1px);
}
</style>

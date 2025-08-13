<!-- <template>
  <header class="main-header">
    <nav>
      <router-link to="/" class="logo">E-Commerce</router-link>
      <div class="nav-links">
        <router-link to="/products">Products</router-link>
        <router-link to="/cart">Cart</router-link>
        <router-link to="/orders">Orders</router-link>
        <template v-if="authStore.isAuthenticated">
          <span>Hello, {{ authStore.user?.full_name || authStore.user?.mobile }}</span>
          <button @click="handleLogout">Logout</button>
        </template>
        <template v-else>
          <router-link to="/request-otp">Login</router-link>
        </template>
      </div>
    </nav>
  </header>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth';
import { useRouter } from 'vue-router';

const authStore = useAuthStore();
const router = useRouter();

const handleLogout = () => {
  authStore.logout();
  router.push('/request-otp');
};
</script>

<style scoped>
.main-header {
  background-color: #333;
  color: white;
  padding: 15px 20px;
  box-shadow: 0 2px 5px rgba(0,0,0,0.2);
}
nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  max-width: 1200px;
  margin: 0 auto;
}
.logo {
  font-size: 1.5em;
  font-weight: bold;
  color: white;
  text-decoration: none;
}
.nav-links a, .nav-links button {
  color: white;
  text-decoration: none;
  margin-left: 20px;
  padding: 8px 12px;
  border-radius: 4px;
  transition: background-color 0.3s ease;
  background: none;
  border: none;
  cursor: pointer;
  font-size: 1em;
}
.nav-links a:hover, .nav-links button:hover {
  background-color: #555;
}
.nav-links span {
  margin-left: 20px;
  font-weight: bold;
}
</style> -->


<template>
  <header class="header">
    <div class="container header-content">
      <!-- Logo -->
      <router-link to="/" class="logo">MyStore</router-link>

      <!-- Navigation -->
      <nav class="nav">
        <router-link to="/products">Products</router-link>

        <router-link to="/orders">Orders</router-link>
        
        <!-- Cart Icon -->
        <router-link to="/cart" class="cart-icon">
          🛒
        </router-link>

        

        <template v-if="authStore.isAuthenticated">
          <span class="welcome">Hello, {{ authStore.user?.full_name || authStore.user?.mobile }}</span>
          <button @click="handleLogout" class="logout-btn">Logout</button>
        </template>
        <template v-else>
          <router-link to="/request-otp">Login</router-link>
        </template>
      </nav>
    </div>
  </header>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth';
import { useRouter } from 'vue-router';

const authStore = useAuthStore();
const router = useRouter();

const handleLogout = () => {
  authStore.logout();
  router.push('/request-otp');
};
</script>

<style scoped>
.header {
  background: white;
  box-shadow: 0 2px 5px rgba(0,0,0,0.05);
  padding: 0.8rem 0;
}

.header-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  max-width: 1200px;
  margin: 0 auto;
}

.logo {
  font-size: 1.4rem;
  font-weight: bold;
  color: #ff6b6b;
  text-decoration: none;
}

.nav {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.nav a {
  color: #333;
  font-weight: 500;
  text-decoration: none;
  transition: color 0.2s ease;
}

.nav a:hover {
  color: #ff6b6b;
}

/* Force red cart icon */
.cart-icon {
  font-size: 1.4rem;
  color: red !important;
  transition: transform 0.2s ease, color 0.2s ease;
}

.cart-icon:hover {
  color: #ff4c4c !important;
  transform: scale(1.2);
}

.cart-icon:active {
  transform: scale(0.9);
}

/* Welcome text */
.welcome {
  margin-left: 0.5rem;
  font-weight: bold;
  color: #555;
}

/* Logout button */
.logout-btn {
  background: #ff6b6b;
  color: white;
  border: none;
  padding: 0.4rem 0.8rem;
  border-radius: 4px;
  font-size: 0.9rem;
  cursor: pointer;
  transition: background 0.2s ease;
}

.logout-btn:hover {
  background: #ff4c4c;
}

/* Add to Cart button hover */
button,
.router-link-active + button,
button.add-to-cart {
  background: #28a745;
  color: white;
  border: none;
  padding: 0.4rem 0.8rem;
  border-radius: 4px;
  cursor: pointer;
  transition: background 0.2s ease;
}

button:hover,
button.add-to-cart:hover {
  background: #218838;
}

/* Mobile responsive */
@media (max-width: 768px) {
  .nav {
    flex-wrap: wrap;
    justify-content: center;
    margin-top: 0.5rem;
  }
}
</style>

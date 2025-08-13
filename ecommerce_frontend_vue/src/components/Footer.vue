<!-- <template>
  <footer class="main-footer">
    <p>&copy; {{ currentYear }} E-Commerce App. All rights reserved.</p>
  </footer>
</template>

<script setup>
import { ref } from 'vue';
const currentYear = ref(new Date().getFullYear());
</script>

<style scoped>
.main-footer {
  background-color: #333;
  color: white;
  text-align: center;
  padding: 20px;
  margin-top: 30px;
  box-shadow: 0 -2px 5px rgba(0,0,0,0.2);
}
</style> -->







<template>
  <footer class="footer">
    <div class="footer-container">
      <!-- Brand -->
      <div class="footer-brand">
        <h2>E-Shop</h2>
        <p>Your trusted online store for the best deals.</p>
      </div>

      <!-- Links -->
      <div class="footer-links">
        <h3>Quick Links</h3>
        <ul>
          <li><a href="#">Home</a></li>
          <li><a href="/">Shop</a></li>
          <li><router-link to="/cart" class="cart-icon"> Cart </router-link></li>
          <li><a href="#">Contact</a></li>
        </ul>
      </div>

      <!-- Contact -->
      <div class="footer-contact">
        <h3>Contact Us</h3>
        <p>Email: support@eshop.com</p>
        <p>Phone: +91 98765 43210</p>
      </div>
    </div>

    <div class="footer-bottom">
      <p>&copy; 2025 E-Shop. All rights reserved.</p>
    </div>
  </footer>
</template>

<script>
export default {
  name: "Footer",
};
</script>

<style scoped>
.footer {
  background-color: #222;
  color: white;
  padding: 2rem 1rem 1rem;
  margin-top: 2rem;
}

.footer-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 1.5rem;
  max-width: 1100px;
  margin: auto;
}

.footer h2, .footer h3 {
  margin-bottom: 0.6rem;
}

.footer p {
  color: #ccc;
  font-size: 0.9rem;
}

.footer a {
  color: #ccc;
  text-decoration: none;
  transition: color 0.2s;
}

.footer a:hover {
  color: #ff6b6b;
}

.footer-links ul {
  list-style: none;
  padding: 0;
}

.footer-links li {
  margin-bottom: 0.4rem;
}

.footer-bottom {
  text-align: center;
  margin-top: 1.5rem;
  font-size: 0.8rem;
  border-top: 1px solid rgba(255,255,255,0.1);
  padding-top: 0.8rem;
}
</style>

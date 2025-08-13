<template>
  <div class="auth-container">
    <h2>Verify OTP</h2>
    <form @submit.prevent="handleSubmit">
      <div class="form-group">
        <label for="mobile">Mobile Number:</label>
        <input type="text" id="mobile" v-model="mobile" required :disabled="!!$route.query.mobile" />
      </div>
      <div class="form-group">
        <label for="otp">OTP:</label>
        <input type="text" id="otp" v-model="otp" required />
      </div>
      <button type="submit">Verify OTP</button>
      <p v-if="error" class="error">{{ error }}</p>
    </form>
    <p>Didn't receive OTP? <router-link to="/request-otp">Request again</router-link></p>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import { useAuthStore } from '@/stores/auth';

const mobile = ref('');
const otp = ref('');
const error = ref('');
const router = useRouter();
const route = useRoute();
const authStore = useAuthStore();

onMounted(() => {
  if (route.query.mobile) {
    mobile.value = route.query.mobile;
  }
});

const handleSubmit = async () => {
  error.value = '';
  try {
    await authStore.verifyOtp(mobile.value, otp.value);
    router.push('/products'); // Redirect to product list on successful login
  } catch (err) {
    error.value = err.detail || 'Failed to verify OTP.';
  }
};
</script>

<style scoped>
/* Same styles as RequestOTP.vue */
</style>
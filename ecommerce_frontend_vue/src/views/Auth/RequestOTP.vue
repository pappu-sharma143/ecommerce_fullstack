<template>
  <div class="auth-container">
    <h2>Request OTP</h2>
    <form @submit.prevent="handleSubmit">
      <div class="form-group">
        <label for="mobile">Mobile Number:</label>
        <input type="text" id="mobile" v-model="mobile" required />
      </div>
      <button type="submit">Request OTP</button>
      <p v-if="message" class="message">{{ message }}</p>
      <p v-if="error" class="error">{{ error }}</p>
    </form>
    <p>Already have an OTP? <router-link to="/verify-otp">Verify here</router-link></p>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { useAuthStore } from '@/stores/auth';

const mobile = ref('');
const message = ref('');
const error = ref('');
const router = useRouter();
const authStore = useAuthStore();

const handleSubmit = async () => {
  message.value = '';
  error.value = '';
  try {
    const data = await authStore.requestOtp(mobile.value);
    message.value = `OTP sent to ${data.mobile}. (OTP: ${data.otp} for dev)`;
    router.push({ name: 'VerifyOTP', query: { mobile: mobile.value } });
  } catch (err) {
    error.value = err.detail || 'Failed to request OTP.';
  }
};
</script>

<style scoped>
.auth-container {
  max-width: 400px;
  margin: 50px auto;
  padding: 20px;
  border: 1px solid #ccc;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  text-align: center;
}
.form-group {
  margin-bottom: 15px;
}
label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
}
input[type="text"] {
  width: calc(100% - 20px);
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
}
button {
  background-color: #007bff;
  color: white;
  padding: 10px 15px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
}
button:hover {
  background-color: #0056b3;
}
.message {
  color: green;
  margin-top: 10px;
}
.error {
  color: red;
  margin-top: 10px;
}
</style>
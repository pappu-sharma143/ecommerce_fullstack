    // src/services/api.js
    import axios from 'axios';
    import { useAuthStore } from '@/stores/auth'; // Import auth store

    const api = axios.create({
      baseURL: import.meta.env.VITE_API_BASE_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Request interceptor to add Authorization header
    api.interceptors.request.use(config => {
      const authStore = useAuthStore();
      const token = authStore.accessToken; // Get token from Pinia store
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
      return config;
    }, error => {
      return Promise.reject(error);
    });

    // Response interceptor for handling token expiration (optional, but good practice)
    api.interceptors.response.use(response => response, async error => {
      const originalRequest = error.config;
      // Example: if 401 and not a login/refresh request, try to refresh token
      if (error.response.status === 401 && !originalRequest._retry) {
        originalRequest._retry = true;
        const authStore = useAuthStore();
        try {
          await authStore.refreshAccessToken(); // Attempt to refresh
          // Retry the original request with the new token
          originalRequest.headers.Authorization = `Bearer ${authStore.accessToken}`;
          return api(originalRequest);
        } catch (refreshError) {
          authStore.logout(); // Logout if refresh fails
          // Redirect to login page (using router)
          // router.push('/login'); // You'd need to import router here
          return Promise.reject(refreshError);
        }
      }
      return Promise.reject(error);
    });

    export default api;
    
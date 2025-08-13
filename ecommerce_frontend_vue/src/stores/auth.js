    import { defineStore } from 'pinia';
    import api from '@/services/api';

    export const useAuthStore = defineStore('auth', {
      state: () => ({
        user: null,
        accessToken: localStorage.getItem('access_token') || null,
        refreshToken: localStorage.getItem('refresh_token') || null,
      }),
      getters: {
        isAuthenticated: (state) => !!state.accessToken,
      },
      actions: {
        async requestOtp(mobile) {
          try {
            const response = await api.post('/auth/request-otp/', { mobile });
            return response.data;
          } catch (error) {
            throw error.response.data;
          }
        },
        async verifyOtp(mobile, otp) {
          try {
            const response = await api.post('/auth/verify-otp/', { mobile, otp });
            this.user = response.data.user;
            this.accessToken = response.data.access;
            this.refreshToken = response.data.refresh;
            localStorage.setItem('access_token', this.accessToken);
            localStorage.setItem('refresh_token', this.refreshToken);
            return response.data;
          } catch (error) {
            throw error.response.data;
          }
        },
        logout() {
          this.user = null;
          this.accessToken = null;
          this.refreshToken = null;
          localStorage.removeItem('access_token');
          localStorage.removeItem('refresh_token');
        },
        initializeAuth() {
          // This action runs on app startup to check for existing tokens
          if (this.accessToken && this.refreshToken) {
            // Optionally, you could add logic here to validate the token
            // or fetch user details if needed, e.g., by calling a /me endpoint.
            // For now, we just assume if tokens exist, user is potentially authenticated.
            // The API interceptor will handle actual token validity.
          }
        }
      },
    });
    
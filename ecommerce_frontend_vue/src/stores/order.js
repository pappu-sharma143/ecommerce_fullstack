    import { defineStore } from 'pinia';
    import api from '@/services/api';

    export const useOrderStore = defineStore('order', {
      state: () => ({
        orders: [],
        loading: false,
        error: null,
      }),
      actions: {
        async fetchOrders() {
          this.loading = true;
          this.error = null;
          try {
            const response = await api.get('/orders/');
            this.orders = response.data;
          } catch (err) {
            this.error = 'Failed to fetch orders.';
            console.error(err);
          } finally {
            this.loading = false;
          }
        },
        async createOrder(payload) { // payload: { items: [{ product_id, quantity }], payment_mode }
          this.loading = true;
          this.error = null;
          try {
            const response = await api.post('/orders/create/', payload);
            // Assuming the backend returns the created orders, add them to the list
            this.orders.unshift(...response.data); // Add new orders to the beginning
            return response.data;
          } catch (err) {
            this.error = 'Failed to create order.';
            console.error(err);
            throw err;
          } finally {
            this.loading = false;
          }
        },
        async cancelOrder(orderId) {
          this.loading = true;
          this.error = null;
          try {
            await api.post(`/orders/${orderId}/cancel/`);
            const order = this.orders.find(o => o.id === orderId);
            if (order) {
              order.cancelled = true; // Update status locally
            }
          } catch (err) {
            this.error = 'Failed to cancel order.';
            console.error(err);
            throw err;
          } finally {
            this.loading = false;
          }
        },
      },
    });
    
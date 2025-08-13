    import { defineStore } from 'pinia';
    import api from '@/services/api';

    export const useCartStore = defineStore('cart', {
      state: () => ({
        items: [],
        loading: false,
        error: null,
      }),
      getters: {
        totalItems: (state) => state.items.reduce((sum, item) => sum + item.quantity, 0),
        totalPrice: (state) => state.items.reduce((sum, item) => sum + (item.product.price * item.quantity), 0),
      },
      actions: {
        async fetchCartItems() {
          this.loading = true;
          this.error = null;
          try {
            const response = await api.get('/cart/');
            this.items = response.data;
          } catch (err) {
            this.error = 'Failed to fetch cart items.';
            console.error(err);
          } finally {
            this.loading = false;
          }
        },
        async addItem(payload) { // payload: { product_id, quantity }
          this.loading = true;
          this.error = null;
          try {
            const response = await api.post('/cart/', payload);
            // Update existing item or add new one
            const existingItemIndex = this.items.findIndex(item => item.product.id === response.data.product.id);
            if (existingItemIndex > -1) {
              this.items[existingItemIndex] = response.data;
            } else {
              this.items.push(response.data);
            }
          } catch (err) {
            this.error = 'Failed to add item to cart.';
            console.error(err);
            throw err; // Re-throw to allow component to catch
          } finally {
            this.loading = false;
          }
        },
        async updateItemQuantity(itemId, quantity) {
          this.loading = true;
          this.error = null;
          try {
            const response = await api.post(`/cart/${itemId}/`, { quantity });
            const index = this.items.findIndex(item => item.id === itemId);
            if (index > -1) {
              this.items[index] = response.data;
            }
          } catch (err) {
            this.error = 'Failed to update item quantity.';
            console.error(err);
            throw err;
          } finally {
            this.loading = false;
          }
        },
        async removeItem(itemId) {
          this.loading = true;
          this.error = null;
          try {
            await api.delete(`/cart/${itemId}/`);
            this.items = this.items.filter(item => item.id !== itemId);
          } catch (err) {
            this.error = 'Failed to remove item from cart.';
            console.error(err);
            throw err;
          } finally {
            this.loading = false;
          }
        },
        clearCart() {
          this.items = [];
        }
      },
    });
    
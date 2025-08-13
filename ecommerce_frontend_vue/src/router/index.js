    import { createRouter, createWebHistory } from 'vue-router';
    import { useAuthStore } from '@/stores/auth';

    import RequestOTP from '@/views/Auth/RequestOTP.vue';
    import VerifyOTP from '@/views/Auth/VerifyOTP.vue';
    import ProductList from '@/views/Products/ProductList.vue';
    import ProductDetail from '@/views/Products/ProductDetail.vue';
    import CartView from '@/views/Cart/CartView.vue';
    import OrderList from '@/views/Orders/OrderList.vue';
    import NotFound from '@/views/NotFound.vue';

    const routes = [
      { path: '/', redirect: '/products' },
      { path: '/request-otp', name: 'RequestOTP', component: RequestOTP },
      { path: '/verify-otp', name: 'VerifyOTP', component: VerifyOTP },
      { path: '/products', name: 'ProductList', component: ProductList },
      { path: '/products/:id', name: 'ProductDetail', component: ProductDetail, props: true },
      { path: '/cart', name: 'CartView', component: CartView, meta: { requiresAuth: true } },
      { path: '/orders', name: 'OrderList', component: OrderList, meta: { requiresAuth: true } },
      { path: '/:pathMatch(.*)*', name: 'NotFound', component: NotFound },
    ];

    const router = createRouter({
      history: createWebHistory(),
      routes,
    });

    router.beforeEach((to, from, next) => {
      const authStore = useAuthStore();
      if (to.meta.requiresAuth && !authStore.isAuthenticated) {
        next('/request-otp');
      } else {
        next();
      }
    });

    export default router;
    
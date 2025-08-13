from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from .models import User, Product, CartItem, Order

@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display = ('mobile', 'full_name', 'is_staff', 'is_active')
    ordering = ('mobile',)
    search_fields = ('mobile', 'full_name')
    fieldsets = (
        (None, {'fields': ('mobile', 'full_name', 'password')}),
        ('Permissions', {'fields': ('is_staff', 'is_active')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('mobile', 'full_name', 'password1', 'password2', 'is_staff', 'is_active'),
        }),
    )

admin.site.register(Product)
admin.site.register(CartItem)
admin.site.register(Order)

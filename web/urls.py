# from django.contrib import admin
from django.urls import path
from . import views 
# from .views import (shop)

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('register/', views.register, name='register'),
    path('login/', views.custom_login_view, name='login'),
    path('',views.base,name='base'),
    path('shop/', views.shop, name='shop'),
    path('new_arrivals/', views.new_arrivals, name='new_arrivals'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
]
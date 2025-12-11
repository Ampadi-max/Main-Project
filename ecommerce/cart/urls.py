"""
URL configuration for ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from cart import views
app_name = 'cart'
urlpatterns = [
    path("addtocart/<int:i>",views.AddToCart.as_view(), name="addtocart"),
    path("cartview",views.CartView.as_view(), name="cartview"),
    path("cartdecrement/<int:i>",views.CartdecrementView.as_view(), name="cartdecrement"),
    path("remove/<int:i>",views.Removefromcart.as_view(), name="removefromcart"),
    path("checkout",views.Checkout.as_view(), name="checkout"),
    path("payment_success",views.Payment_success.as_view(), name="payment_success"),
    path('orders',views.Orders.as_view(),name="orders"),
]
from django.conf.urls.static import static
from django.conf import settings

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
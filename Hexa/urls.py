from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # Root of the app — this is what gets included above
    path('about', views.about, name='about'),
    path('contact', views.contact, name='contact'),
    path('products', views.products, name='products'),
    path('single_product', views.single_product, name='single_product'),
]
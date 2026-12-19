from django.urls import path

from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.home, name='home'),
    path('san-pham/', views.product_list, name='product_list'),
    path('san-pham/<int:pk>/', views.product_detail, name='product_detail'),
    path('bai-viet/', views.post_list, name='post_list'),
    path('bai-viet/<int:pk>/', views.post_detail, name='post_detail'),
    path('gioi-thieu/', views.about, name='about'),
    path('lien-he/', views.contact, name='contact'),
]

from django.urls import path

from . import views

app_name = 'adminpanel'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('dang-nhap/', views.login_view, name='login'),
    path('dang-xuat/', views.logout_view, name='logout'),
    path('them-quan-tri-vien/', views.register, name='register'),
    
    path('san-pham/', views.product_list, name='product_list'),
    path('san-pham/them/', views.product_form, name='product_create'),
    path('san-pham/<int:pk>/sua/', views.product_form, name='product_edit'),
    path('san-pham/<int:pk>/xoa/', views.product_delete, name='product_delete'),
    path('specs/<int:pk>/xoa/', views.spec_delete, name='spec_delete'),
    path('images/<int:pk>/xoa/', views.image_delete, name='image_delete'),
    
    path('bai-viet/', views.post_list, name='post_list'),
    path('bai-viet/them/', views.post_form, name='post_create'),
    path('bai-viet/<int:pk>/sua/', views.post_form, name='post_edit'),
    path('bai-viet/<int:pk>/xoa/', views.post_delete, name='post_delete'),

    path('lien-he/', views.contact_list, name='contact_list'),
    path('lien-he/<int:pk>/xu-ly/', views.contact_done, name='contact_done'),
]
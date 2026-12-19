from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from shop.models import Post, Product, ProductImage, ProductSpec


class LoginForm(AuthenticationForm):
    # Không phải quản trị viên thì không cho đăng nhập
    def confirm_login_allowed(self, user):
        if not user.is_staff:
            raise forms.ValidationError('Tài khoản không có quyền quản trị')


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email']


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = '__all__'


# Nhiều dòng thông số và nhiều ảnh phụ cho một sản phẩm
SpecFormSet = forms.inlineformset_factory(
    Product, ProductSpec, fields=['name', 'value'], extra=0, can_delete=False)
ImageFormSet = forms.inlineformset_factory(
    Product, ProductImage, fields=['image'], extra=0, can_delete=False)

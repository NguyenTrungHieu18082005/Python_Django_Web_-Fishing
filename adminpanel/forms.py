from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

INPUT_CLASS = (
    'w-full bg-surface text-on-surface font-body text-body-md px-sm py-sm '
    'border border-border rounded-none focus:outline-none focus:border-primary '
    'focus-visible:ring-2 focus-visible:ring-primary'
)


# Gắn class Tailwind cho mọi ô nhập, các form khác chỉ cần kế thừa
class StyleMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = INPUT_CLASS


class LoginForm(StyleMixin, AuthenticationForm):
    error_messages = {
        'invalid_login': 'Sai tên đăng nhập hoặc mật khẩu',
        'inactive': 'Tài khoản đã bị khóa',
    }

    # Đúng mật khẩu nhưng không phải quản trị viên thì vẫn chặn
    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)
        if not user.is_staff:
            raise forms.ValidationError('Tài khoản không có quyền quản trị')


class RegisterForm(StyleMixin, UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email']

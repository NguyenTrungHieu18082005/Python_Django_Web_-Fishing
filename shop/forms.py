import re

from django import forms

from .models import Contact, Product


class ContactForm(forms.ModelForm):
    product = forms.ModelChoiceField(
        Product.objects.all(), required=False, label='Sản phẩm quan tâm', empty_label='Chọn sản phẩm')

    class Meta:
        model = Contact
        fields = ['full_name', 'phone', 'email', 'product', 'message']

    # Số điện thoại phải có 10 số và bắt đầu bằng 0, cho phép gõ dấu cách
    def clean_phone(self):
        phone = self.cleaned_data['phone'].replace(' ', '')
        if not re.fullmatch(r'0[0-9]{9}', phone):
            raise forms.ValidationError('Số điện thoại không hợp lệ')
        return phone

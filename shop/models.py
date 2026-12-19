from django.db import models


class Category(models.Model):
    name = models.CharField('Tên danh mục', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Danh mục'
        verbose_name_plural = 'Danh mục'

    def __str__(self):
        return self.name


class Brand(models.Model):
    name = models.CharField('Tên thương hiệu', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Thương hiệu'
        verbose_name_plural = 'Thương hiệu'

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField('Tên sản phẩm', max_length=200)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products', verbose_name='Danh mục')
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name='products', verbose_name='Thương hiệu')
    price = models.PositiveIntegerField('Giá')
    sale_price = models.PositiveIntegerField('Giá khuyến mãi', null=True, blank=True)
    short_description = models.CharField('Mô tả ngắn', max_length=300, blank=True)
    description = models.TextField('Mô tả chi tiết', blank=True)
    image = models.ImageField('Ảnh chính', upload_to='products/')
    in_stock = models.BooleanField('Còn hàng', default=True)
    is_featured = models.BooleanField('Sản phẩm nổi bật', default=False)
    created_at = models.DateTimeField('Ngày tạo', auto_now_add=True)

    class Meta:
        verbose_name = 'Sản phẩm'
        verbose_name_plural = 'Sản phẩm'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField('Ảnh phụ', upload_to='products/')


class ProductSpec(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='specs')
    name = models.CharField('Tên thông số', max_length=100)
    value = models.CharField('Giá trị', max_length=200)


class Post(models.Model):
    title = models.CharField('Tiêu đề', max_length=200)
    summary = models.CharField('Tóm tắt', max_length=300, blank=True)
    content = models.TextField('Nội dung')
    image = models.ImageField('Ảnh', upload_to='posts/', blank=True)
    created_at = models.DateTimeField('Ngày đăng', auto_now_add=True)

    class Meta:
        verbose_name = 'Bài viết'
        verbose_name_plural = 'Bài viết'
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Contact(models.Model):
    full_name = models.CharField('Họ tên', max_length=100)
    phone = models.CharField('Số điện thoại', max_length=15)
    email = models.EmailField('Email', blank=True)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Sản phẩm quan tâm')
    message = models.TextField('Nội dung')
    is_handled = models.BooleanField('Đã xử lý', default=False)
    created_at = models.DateTimeField('Ngày gửi', auto_now_add=True)

    class Meta:
        verbose_name = 'Liên hệ'
        verbose_name_plural = 'Liên hệ'
        ordering = ['-created_at']

    def __str__(self):
        return self.full_name
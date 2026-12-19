from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models.functions import Coalesce
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Post, Product


def home(request):
    return render(request, 'home.html', {
        'products': Product.objects.filter(is_featured=True)[:4],   # 4 sản phẩm nổi bật
        'posts': Post.objects.all()[:3],                            # 3 bài viết mới nhất
    })


def product_list(request):
    q = request.GET.get('q', '')
    price = request.GET.get('price', '')
    sort = request.GET.get('sort', '')

    # final_price là giá khách phải trả: có giá khuyến mãi thì lấy, không thì lấy giá gốc
    products = Product.objects.filter(name__icontains=q).annotate(
        final_price=Coalesce('sale_price', 'price'))

    if price == 'under-500':
        products = products.filter(final_price__lt=500000)
    elif price == '500-1500':
        products = products.filter(final_price__gte=500000, final_price__lte=1500000)
    elif price == 'over-1500':
        products = products.filter(final_price__gt=1500000)

    if sort == 'asc':
        products = products.order_by('final_price', 'id')
    elif sort == 'desc':
        products = products.order_by('-final_price', 'id')

    page = Paginator(products, 8).get_page(request.GET.get('page'))
    return render(request, 'product.html', {'page': page, 'q': q, 'price': price, 'sort': sort})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {
        'product': product,
        'related': Product.objects.exclude(pk=pk)[:4],   
    })


def post_list(request):
    page = Paginator(Post.objects.all(), 6).get_page(request.GET.get('page'))
    return render(request, 'blog.html', {'page': page})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog_detail.html', {'post': post})


def contact(request):
    # Bấm "Liên hệ báo giá" ở trang chi tiết thì chọn sẵn sản phẩm đó
    form = ContactForm(request.POST or None, initial={'product': request.GET.get('product')})
    if form.is_valid():
        form.save()
        messages.success(request, 'Đã gửi liên hệ. Chúng tôi sẽ phản hồi sớm nhất!')
        return redirect('shop:contact')
    return render(request, 'connect.html', {'form': form})


def about(request):
    return render(request, 'introduct.html')

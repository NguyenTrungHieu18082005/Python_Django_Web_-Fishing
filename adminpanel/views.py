from django.contrib import messages
from django.contrib.auth import login, logout
from django.core.paginator import Paginator
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from shop.models import Contact, Post, Product, ProductImage, ProductSpec

from .decorators import is_staff_user, staff_required, superuser_required
from .forms import ImageFormSet, LoginForm, PostForm, ProductForm, RegisterForm, SpecFormSet


def login_view(request):
    if is_staff_user(request.user):
        return redirect('adminpanel:dashboard')

    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect('adminpanel:dashboard')
    return render(request, 'adminpanel/login.html', {'form': form})


@require_POST
def logout_view(request):
    logout(request)
    return redirect('adminpanel:login')


@superuser_required
def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)   # tạo user nhưng chưa lưu vào database
        user.is_staff = True             # cho phép vào trang quản trị
        user.save()
        messages.success(request, f'Đã thêm quản trị viên {user.username}')
        return redirect('adminpanel:dashboard')
    return render(request, 'adminpanel/register.html', {'form': form})


@staff_required
def dashboard(request):
    return render(request, 'adminpanel/dashboard.html', {
        'product_count': Product.objects.count(),
        'post_count': Post.objects.count(),
        'pending_count': Contact.objects.filter(is_handled=False).count(),
        'contacts': Contact.objects.all()[:5],   # 5 liên hệ mới nhất
    })

# Product
@staff_required
def product_list(request):
    q = request.GET.get('q', '')
    products = Product.objects.filter(name__icontains=q)
    page = Paginator(products, 10).get_page(request.GET.get('page'))
    return render(request, 'adminpanel/product_list.html', {'page': page, 'q': q})


# Dùng chung cho thêm (không có pk) và sửa (có pk)
@staff_required
def product_form(request, pk=None):
    product = get_object_or_404(Product, pk=pk) if pk else None
    data, files = request.POST or None, request.FILES or None

    form = ProductForm(data, files, instance=product)
    specs = SpecFormSet(data, instance=product)
    images = ImageFormSet(data, files, instance=product)

    if form.is_valid() and specs.is_valid() and images.is_valid():
        product = form.save()
        specs.instance = images.instance = product
        specs.save()
        images.save()
        messages.success(request, 'Đã lưu sản phẩm')
        return redirect('adminpanel:product_list')
    return render(request, 'adminpanel/product_form.html', {
        'form': form, 'specs': specs, 'images': images,
        'title': 'Sửa sản phẩm' if pk else 'Thêm sản phẩm',
    })


@require_POST
@staff_required
def product_delete(request, pk):
    get_object_or_404(Product, pk=pk).delete()
    messages.success(request, 'Đã xóa sản phẩm')
    return redirect('adminpanel:product_list')


# Hai hàm dưới được gọi từ nút Xóa trong form sản phẩm
@require_POST
@staff_required
def spec_delete(request, pk):
    get_object_or_404(ProductSpec, pk=pk).delete()
    return HttpResponse('ok')


@require_POST
@staff_required
def image_delete(request, pk):
    get_object_or_404(ProductImage, pk=pk).delete()
    return HttpResponse('ok')
# End Product

# Blog
@staff_required
def post_list(request):
    page = Paginator(Post.objects.all(), 10).get_page(request.GET.get('page'))
    return render(request, 'adminpanel/post_list.html', {'page': page})


# Dùng chung cho thêm (không có pk) và sửa (có pk)
@staff_required
def post_form(request, pk=None):
    post = get_object_or_404(Post, pk=pk) if pk else None
    form = PostForm(request.POST or None, request.FILES or None, instance=post)
    if form.is_valid():
        form.save()
        messages.success(request, 'Đã lưu bài viết')
        return redirect('adminpanel:post_list')
    return render(request, 'adminpanel/post_form.html', {
        'form': form,
        'title': 'Sửa bài viết' if pk else 'Thêm bài viết',
    })


@require_POST
@staff_required
def post_delete(request, pk):
    get_object_or_404(Post, pk=pk).delete()
    messages.success(request, 'Đã xóa bài viết')
    return redirect('adminpanel:post_list')
# End Blog


@staff_required
def contact_list(request):
    status = request.GET.get('status', '')
    contacts = Contact.objects.select_related('product')
    if status == 'pending':
        contacts = contacts.filter(is_handled=False)
    elif status == 'done':
        contacts = contacts.filter(is_handled=True)
    page = Paginator(contacts, 10).get_page(request.GET.get('page'))
    return render(request, 'adminpanel/contact_list.html', {'page': page, 'status': status})


# Đánh dấu liên hệ là đã xử lý
@require_POST
@staff_required
def contact_done(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    contact.is_handled = True
    contact.save()
    messages.success(request, 'Đã xử lý liên hệ')
    return redirect('adminpanel:contact_list')

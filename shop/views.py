from django.shortcuts import render

from .models import Post, Product


def home(request):
    return render(request, 'home.html', {
        'products': Product.objects.filter(is_featured=True)[:4],   # 4 sản phẩm nổi bật
        'posts': Post.objects.all()[:3],                            # 3 bài viết mới nhất
    })

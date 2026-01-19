from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404
from .models import Blog, Comment
from django.contrib import messages


def index(request):
    # Barcha bloglar, eng yangilari birinchi
    blogs = Blog.objects.all().order_by('-create_date')

    # Pagination - har sahifada 10 ta blog
    paginator = Paginator(blogs, 10)
    page_number = request.GET.get('page')
    blogs = paginator.get_page(page_number)

    context = {
        'blogs': blogs,
    }
    return render(request, 'index.html', context)


def article(request):
    # Barcha bloglar
    blogs = Blog.objects.all().order_by('-create_date')

    # Pagination - har sahifada 6 ta blog
    paginator = Paginator(blogs, 6)
    page_number = request.GET.get('page')
    blogs = paginator.get_page(page_number)

    context = {
        'blogs': blogs,
    }
    return render(request, 'blog.html', context)


def details(request, pk):
    # Bitta blogni olish
    blog = get_object_or_404(Blog, pk=pk)

    # Shu blog uchun barcha kommentlar
    comments = Comment.objects.filter(blog=blog).order_by('-created_at')

    # Agar POST request bo'lsa (komment qo'shish)
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        comment_text = request.POST.get('comment')

        if full_name and email and comment_text:
            Comment.objects.create(
                blog=blog,
                full_name=full_name,
                email=email,
                comment=comment_text
            )
            messages.success(request, 'Kommentingiz qo\'shildi!')
            return redirect('blog_detail', pk=pk)

    context = {
        'blog': blog,
        'comments': comments,
    }
    return render(request, 'blog-single.html', context)


def about(request):
    # Testimonial uchun eng so'nggi 5 ta komment
    testimonials = Comment.objects.all().order_by('-created_at')[:5]

    context = {
        'testimonials': testimonials,
    }
    return render(request, 'about.html', context)


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Xabar yuborildi bildirish
        if name and email and subject and message:
            messages.success(request, 'Xabaringiz muvaffaqiyatli yuborildi!')
            return redirect('contact')
        else:
            messages.error(request, 'Barcha maydonlarni to\'ldiring!')

    return render(request, 'contact.html')
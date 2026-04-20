from django.shortcuts import render, get_object_or_404
from .models import News, Category

# ============================================================
# Bosh sahifa: barcha yangiliklar va texnologiya bo'limi
# ============================================================
def news_list_view(request):
    # Barcha yangiliklar
    news_list = News.objects.all()
    texno_news_list = News.published.filter(category__name='Texnologiya')[:5]
    categories = Category.objects.all()

    context = {
        'news_list': news_list,
        'categories': categories,
        'texno_news_list': texno_news_list,
        'categories' : categories,
    }

    return render(request, 'index.html', context)


# ============================================================
# Yangilik tafsilotlari sahifasi
# ============================================================
def news_details_view(request, slug):
    categories = Category.objects.all()
    news = get_object_or_404(News, slug=slug)

    context = {
        'news': news,
        'categories': categories,

    }

    return render(request, 'detail.html', context)


# ============================================================
# Kategoriya bo‘yicha filtrlangan sahifa
# ============================================================
def category_view(request, id):
    category = get_object_or_404(Category, id=id)
    # Faqat o‘sha kategoriyadagi Published statusdagi yangiliklar
    news_list = News.published.filter(category=category)
    categories = Category.objects.all()

    context = {
        'news_list': news_list,
        'categories': categories,
    }

    return render(request, 'singlez-page.html', context)





def texno_news_view(request):
    # category = Category.objects.get(name=category_name)
    news_list = News.published.filter(category__name='Texnologiya')


    context = {
        'news_list': news_list,
        # 'category': category, 
    }


    return render (request, 'texno_news.html', context)


def category_news_view(request, category_name):
    category = Category.objects.get(name=category_name)
    news_list = News.published.filter(category__name=category_name)

    context = {
        'news_list': news_list,
        'category': category,
    }


    return render(request, 'category_news.html', context)



















from django.urls import path
from .views import news_list_view, news_details_view, category_view, texno_news_view, category_news_view

urlpatterns = [
    path('', news_list_view, name='home_page'),
    path('news/<slug:slug>/', news_details_view, name='news_detail'),
    path('category/<int:id>/', category_view, name='category_page'),
    path('news/<str:category_name/', texno_news_view, name='category_news'), 
]



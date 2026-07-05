from django.urls import path
from . import views 

urlpatterns = [
    path('', views.home, name='home'), 
    path('page2/', views.page_two, name='page_two'),
    path('page3/', views.page_three, name='page_three'),
    path('page4/', views.page_four, name='page_four'),
    path('page5/', views.page_five, name='page_five'),
    path('page6/', views.page_six, name='page_six'),
    path('page7/', views.page_seven, name='page_seven'),
    path('page8/', views.page_eight, name='page_eight'),
]
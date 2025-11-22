from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),   
    path('sync-test/', views.sync_test, name='sync_test'),
    path('thread-test/', views.thread_test, name='thread_test'),
    path('transaction-test/', views.transaction_test, name='transaction_test'),
]

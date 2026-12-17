from django.urls import path
from .views import create_transaction_api, get_daily_sale,get_sale_by_date

urlpatterns = [
        path('create_transaction/', create_transaction_api, name='create_transaction'),
        path('get_sale_by_date/',get_sale_by_date,name='get_sale_by_date'),
        path('get_daily_sale/',get_daily_sale,name='get_daily_sale'),
]
from django.urls import path

from .views import ProductViewsets

urlpatterns = [
    path(route = '',view=ProductViewsets.as_view({'get':'list','post':'create',}),name='Product_page'),
    path(route = '<int:pk>/',view=ProductViewsets.as_view({'get': 'retrieve','delete':'destroy','put':'partial_update'}),name='Product_detail_page')
]

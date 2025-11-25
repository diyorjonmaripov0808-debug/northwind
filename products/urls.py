from itertools import product

from django.urls import path
from unicodedata import category

import products
from products.views import *


urlpatterns = [
    path('salom/',salom),
    path('index/',index,name='index'),
    path('category/<int:pk>',category, name='category'),
    path('add_product/',add_product,name='add_product'),
    path('add_supplier/',add_supplier,name='add_supplier'),

]



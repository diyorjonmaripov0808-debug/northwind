from django.urls import path

import products
from products.views import *


urlpatterns = [
    path('salom/',salom),
    path('index/',index),
]



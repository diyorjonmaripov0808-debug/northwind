from django.contrib import admin
from .models import Products, Categories, Suppliers

# Register your models here.


# admin.site.register([Products,Categories,Suppliers])

class ProductsAdmin(admin.ModelAdmin):
    list_display = ('product_id','product_name','category')
    list_display_links = ['product_id','product_name']
    search_fields = ['product_name']


class CategoriesAdmin(admin.ModelAdmin):
    list_display = ('category_id', 'category_name')
    lest_display_links = ['category_id','category_name']
    search_fields = ['category_name']


admin.site.register(Products,ProductsAdmin)
admin.site.register(Categories,CategoriesAdmin)
admin.site.register(Suppliers)
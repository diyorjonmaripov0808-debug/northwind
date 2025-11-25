from django.db import models

class Categories(models.Model):
    category_id = models.SmallIntegerField(primary_key=True)
    category_name = models.CharField(max_length=15)
    description = models.TextField(null=True, blank=True)
    picture = models.ImageField(upload_to='categories/', null=True, blank=True)
    created_ed = models.DateTimeField(auto_now_add=True)
    updated_ed = models.DateTimeField(auto_now=True)



    def __str__(self):
        return self.category_name


    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['category_id']


class Suppliers(models.Model):
    supplier_id = models.SmallIntegerField(primary_key=True)
    company_name = models.CharField(max_length=40)
    contact_name = models.CharField(max_length=30, null=True, blank=True)
    contact_title = models.CharField(max_length=30, null=True, blank=True)
    address = models.CharField(max_length=60, null=True, blank=True)
    city = models.CharField(max_length=15, null=True, blank=True)
    region = models.CharField(max_length=15, null=True, blank=True)
    postal_code = models.CharField(max_length=10, null=True, blank=True)
    country = models.CharField(max_length=15, null=True, blank=True)
    phone = models.CharField(max_length=24, null=True, blank=True)
    fax = models.CharField(max_length=24, null=True, blank=True)
    homepage = models.TextField(null=True, blank=True)
    created_ed = models.DateTimeField(auto_now_add=True)
    updated_ed = models.DateTimeField(auto_now=True)



    def __str__(self):
        return self.company_name

    class Meta:
        verbose_name = 'Supplier'
        verbose_name_plural = 'Suppliers'
        ordering = ['supplier_id']





class Products(models.Model):
    product_id = models.SmallIntegerField(primary_key=True)
    product_name = models.CharField(max_length=40)
    supplier = models.ForeignKey(Suppliers,on_delete=models.SET_NULL,null=True,blank=True)
    category = models.ForeignKey(Categories,on_delete=models.SET_NULL,null=True,blank=True)
    quantity_per_unit = models.CharField(max_length=20, null=True, blank=True)
    unit_price = models.FloatField(null=True, blank=True)
    units_in_stock = models.SmallIntegerField(null=True, blank=True)
    units_on_order = models.SmallIntegerField(null=True, blank=True)
    reorder_level = models.SmallIntegerField(null=True, blank=True)
    discontinued = models.BooleanField(default=False)
    created_ed = models.DateTimeField(auto_now_add=True)
    updated_ed = models.DateTimeField(auto_now=True)
    photo = models.ImageField(upload_to='photos_products/', blank=True, null=True)


    def __str__(self):
        return self.product_name

    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        ordering = ['product_id']
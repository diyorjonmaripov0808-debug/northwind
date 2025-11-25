from django import forms

from products.models import *


class ProductForm(forms.ModelForm):
    class Meta:
         products = Products.objects.all()
         model = Products
         fields = '__all__'

         widgets = {
             'product_name': forms.TextInput(attrs={'class': 'form-control'}),
             'supplier': forms.Select(attrs={'class': 'form-control'}),
             'category': forms.Select(attrs={'class': 'form-control'}),
             'quantity_per_unit': forms.NumberInput(attrs={'class': 'form-control'}),
             'units_in_stock': forms.NumberInput(attrs={'class': 'form-control'}),
             'units_on_order': forms.NumberInput(attrs={'class': 'form-control'}),
             'reorder_level': forms.NumberInput(attrs={'class': 'form-control'}),
             'description': forms.Textarea(attrs={'class': 'form-control'}),
             'unit_price': forms.NumberInput(attrs={'class': 'form-control'}),
             'photo': forms.FileInput(attrs={'class': 'form-control'}),
         }



class SupplierForm(forms.ModelForm):
    class Meta:
        products = Products.objects.all()
        model = Suppliers
        fields = '__all__'

        widgets = {
            'company_name': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_name': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_title': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'region': forms.TextInput(attrs={'class': 'form-control'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'fax': forms.TextInput(attrs={'class': 'form-control'}),
            'homepage': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
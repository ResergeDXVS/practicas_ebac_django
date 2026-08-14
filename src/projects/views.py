from django.views.generic import (
    View,
    ListView,
    TemplateView,
    RedirectView, 
    DetailView, 
    CreateView, 
    DeleteView, 
    UpdateView

)
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from django.contrib.auth.mixins import LoginRequiredMixin


from .models import Product, DigitalProducts
from .mixins import TemplateTitleMixin
from .forms import ProductModelForm

from rest_framework import generics
from .pagination import ProductPagination, ProductLOPagination, ProductCursorPagination
from .serializers import ProductSerializer


class DigitalProductListView(ListView, TemplateTitleMixin):
    model = DigitalProducts
    template_name = "products/product_list.html"
    title = "Productos digitales"


class ProductListView(ListView,TemplateTitleMixin):
    #app_label="products"
    #model=Product
    #view_name=list
    #template_name=<appname>/<model>_<view_name>.html
    #template_name=products/product_list.html
    model = Product
    title = "Productos físicos"


class ProductDetailView(DetailView):
    model = Product

class ProductIDRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        url_params = self.kwargs
        pk = url_params.get("pk")
        obj = get_object_or_404(Product,pk=pk)
        slug = obj.slug
        return f"/products/products/{slug}"
    
class ProductRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        url_params = self.kwargs
        slug = url_params.get("slug")
        return f"/products/products/{slug}"
    
class ProtectedProductDetailView(LoginRequiredMixin,DetailView):
    model = Product

class ProtectedProductUpdateView(LoginRequiredMixin,UpdateView):
    form_class = ProductModelForm
    template_name = "projects/product_detail.html"

    def get_queryset(self):
        return Product.objects.filter(user=self.request.user)
    def get_success_url(self):
        return self.object.get_edit_url()   

class ProtectedProductDeleteView(LoginRequiredMixin,DeleteView):
    template_name = "forms-delete.html"

    def get_queryset(self):
        return Product.objects.filter(user=self.request.user)
    def get_success_url(self):
        return "/products/products"

class ProtectedProductCreateView(LoginRequiredMixin,CreateView):
    form_class = ProductModelForm
    template_name = "forms.html"

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
#Creación de lista protegida

class ProtectedListView(LoginRequiredMixin,TemplateTitleMixin,ListView):
    model = Product
    template_name = "/projects/product_list.html"
    title = "Mis productos"
    
    def get_queryset(self):
        return Product.objects.filter(user=self.request.user)
    
class ProductListView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = ProductCursorPagination



from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, HttpResponseRedirect
from django.db.models import Q
from .models import ProductModel
from .forms import ProductModelForm
#Create your views here.
# def home(request):
#     html = """
#         <!DOCTYPE html>
#         <html>
#             <head>
#                 <style>
#                     h1{
#                         color:blue;
#                     }
#                 </style>
#             </head>
#             <body>
#                 <h1>HolaMundo</h1>
#             </body>
#         </html>
#     """
#     return HttpResponse(html)

# # def home(request):
# #     response = HttpResponse()
# #     response.content = "Algun contenido de prueba"
# #     response.write("<p>Pagina no encontrada</p>")
# #     response.status_code = 404
# #     return response

# def redirect_to_test(request):
#     return HttpResponseRedirect("/ecommerce/")

def product_model_detail_view(request,product_id):
    instance = get_object_or_404(ProductModel,id=product_id)
    context = {
        "product":instance
    }
    template="ecommerce/detail_view.html"
    return render(request,template,context)


# def product_model_list_view(request):
#     print(request.user)
#     queryset = ProductModel.objects.all()

    
#     context = {
#         "products": queryset,
#     }

#     if request.user.is_authenticated:
#         template = "ecommerce/list_view.html"
#     else:
#         template = "ecommerce/list_view_public.html"
#     return render(request,template,context)

def product_model_list_view(request):
    query = request.GET.get("q",None)
    queryset = ProductModel.objects.all()

    if query is not None:
        queryset = queryset.filter(
            Q(title__icontains=query) |
            Q(price__icontains=query)
        )
    
    context = {
        "products": queryset,
    }

    if request.user.is_authenticated:
        template = "ecommerce/list_view.html"
    else:
        template = "ecommerce/list_view_public.html"
    return render(request,template,context)

@login_required
def login_required_view(request):
    print(request.user)
    queryset = ProductModel.objects.all()

    
    context = {
        "products": queryset,
    }

    if request.user.is_authenticated:
        template = "ecommerce/list_view.html"
    else:
        template = "ecommerce/list_view_public.html"
    return render(request,template,context)

#Vista de creación
def product_model_create_view(request):
    form = ProductModelForm(request.POST or None)
    if form.is_valid():
        instance = form.save(commit=False)
        instance.save()
        messages.success(request,"Producto creado")
        return HttpResponseRedirect("/ecommerce/{product_id}".format(product_id=instance.id))
    context = { "form":form }
    template = "ecommerce/create_view.html"
    return render(request, template, context)

#Vista de actualización

def product_model_update_view(request, product_id=None):
    instance = get_object_or_404(ProductModel,id=product_id)
    form = ProductModelForm(request.POST or None,instance=instance)
    if form.is_valid():
        instance = form.save(commit=False)
        instance.save()
        messages.success(request,"Producto actualizado")
        return HttpResponseRedirect("/ecommerce/{product_id}".format(product_id=instance.id))
    context = { "form":form }
    template = "ecommerce/update_view.html"
    return render(request, template, context)


#Vista de eliminación
def product_model_delete_view(request,product_id):
    instance = get_object_or_404(ProductModel,id=product_id)
    if request.method == "POST":
        instance.delete()
        messages.success(request, "Producto Eliminado")
        return HttpResponseRedirect("/ecommerce/")
    context = {
        "product":instance
    }
    template="ecommerce/delete_view.html"
    return render(request,template,context)
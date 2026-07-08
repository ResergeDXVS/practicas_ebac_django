from django.shortcuts import render
from django.forms import formset_factory, modelformset_factory
# Create your views here.
from .forms import TestForm, ProductModelForm
from .models import Product

def home2(request):
    # initial_data = {
    #     "un_texto":"Texto inicial",
    #     "booleano":True,
    #     #"entero":100,
    #     #"correo":"test@test.com",
    # }
    # form = TestForm(request.POST or None, initial = initial_data)
    form = ProductModelForm(request.POST or None)
    if form.is_valid():
        #Si es form, no es necesario guardar
        #print(form.cleaned_data)

        #Si es modelform es necesario agregarlo
        product = form.save(commit=False)  # crea instancia pero no guarda aún
        # aquí podrías modificar algo antes de guardar, ej. product.user = request.user
        product.save()  # guarda en la base de datos
        print("Producto guardado:", product)
    return render(request,"forms.html", {"form":form})

def home3(request):
    TestFormSet = formset_factory(TestForm,extra=3)
    formset = TestFormSet(request.POST or None)
    for form in formset:
        print(form.data)
    context = {
        "formset":formset
    }
    return render(request,"formset_view.html", context)

def home(request):
    ProductModelFormSet = modelformset_factory(Product,form=ProductModelForm)
    formset = ProductModelFormSet(request.POST or None, queryset=Product.objects.all())
    print("formset.data")
    print(formset.data)
    
    print("formset.errors")
    print(formset.errors)
    
    #formset.clean()
    if formset.is_valid():
        print("ModelFormset es valido")
        formset.save()
    
    context = {
        "formset":formset
    }
    return render(request,"formset_view.html", context)

from django.urls import path

from ecommerce import views

urlpatterns = [
    path("", views.product_model_list_view, name="home"),
    path("<int:product_id>", views.product_model_detail_view, name="detail"),
]

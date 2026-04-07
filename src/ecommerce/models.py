from django.db import models
from django.conf import settings
from django.db.models.signals import pre_save
from django.utils.text import slugify

from .validators import validate_blocked_words
from base.models import BasePublishModel

User = settings.AUTH_USER_MODEL

class ProductModel(BasePublishModel):

    title = models.TextField()
    price = models.FloatField()
    description = models.CharField(null=True)
    seller = models.CharField(null=True)
    color = models.CharField(null=True)
    product_dimensions = models.CharField(null=True)
    slug = models.SlugField(null=True, blank=True,db_index=True)
    user = models.ForeignKey(User,null=True,on_delete=models.SET_NULL)

    def get_absolute_url(self):
        return f"/product/{self.slug}"
    

    def save(self,*args,**kwargs): 
        validate_blocked_words(self.title)
        super().save(*args,**kwargs)


def slugify_pre_save(sender, instance, *args, **kwargs):
    if instance.slug is None or instance.slug=="":
        new_slug = slugify(instance.title)
        MyClass = instance.__class__
        qs = MyClass.objects.filter(slug__startswith=new_slug).exclude(id=instance.id)
        if qs.count() == 0:
            instance.slug = new_slug
        else:
            instance.slug = f"{new_slug}-{qs.count()}"

pre_save.connect(slugify_pre_save,sender=ProductModel)
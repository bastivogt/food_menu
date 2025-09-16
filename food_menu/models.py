from django.db import models
from django.utils.html import format_html

from django.contrib import admin


class Category(models.Model):
    title = models.CharField(max_length=50, verbose_name="Title", unique=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title}"
    
    class Meta:
        ordering = [
            "-updated_at"
        ]
        verbose_name = "Category"
        verbose_name_plural = "Categories"




class FoodImage(models.Model):
    title = models.CharField(max_length=50, verbose_name="Title")
    image = models.ImageField(upload_to="uploads/food_menu/images", verbose_name="Image")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"#{self.id} - {self.title}"
    

    def delete(self, *args, **kwargs):
        self.image.delete()
        return super().delete(*args, **kwargs)
    

    @admin.display(description="Image Preview")
    def get_image_tag(self):
        if self.image:
            img_tag = f'<img src="{self.image.url}" alt="{self.title}" title="{self.title}" style="width: 80px; height: 80px; object-fit: cover;" />'
            return format_html(img_tag)
        return None
    
    @admin.display(description="Image Preview Link")
    def get_image_tag_link(self):
        if self.image:
            a_tag = f'<a href="{self.image.url}" title="{self.title}" target="_blank">{self.get_image_tag()}</a>'
            return format_html(a_tag)
        return None
    

    @admin.display(description="Image URL")
    def get_image_url(self):
        if self.image:
            return self.image.url
        return None


    class Meta:
        ordering = [
            "-updated_at"
        ]
        verbose_name = "Food Image"





class FoodItem(models.Model):
    title = models.CharField(max_length=200, verbose_name="Title")
    description = models.TextField(null=True, blank=True, verbose_name="Description")
    price = models.DecimalField(max_digits=100000000, decimal_places=2, verbose_name="Price")
    categories = models.ManyToManyField(Category, blank=True, null=True, verbose_name="Categories", related_name="food_items")
    image = models.ForeignKey(FoodImage, blank=True, null=True, on_delete=models.SET_NULL, verbose_name="Image", related_name="food_item")

    published = models.BooleanField(default=True, verbose_name="Published")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @admin.display(description="Categories")
    def get_categories_str(self):
        all_categories = self.categories.all()
        all_titles = [item.title for item in all_categories]
        return ", ".join(all_titles)
    

    @admin.display(description="ImagePreview")
    def get_image_tag(self):
        if self.image:
            return self.image.get_image_tag()
        return None
    
    @admin.display(description="Image Preview Link")
    def get_image_tag_link(self):
        if self.image:
            return self.image.get_image_tag_link()
        return None
    
    @admin.display(description="Image URL")
    def get_image_url(self):
        if self.image:
            return self.image.get_image_url()
        return None

    def __str__(self):
        return f"#{self.id} - {self.title}"
    
    class Meta:
        ordering = [
            "-updated_at"
        ]
        verbose_name = "Food Item"

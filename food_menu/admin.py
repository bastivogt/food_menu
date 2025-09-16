from django.contrib import admin

from food_menu.models import FoodItem, Category, FoodImage


class CategoryAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "title",
        "created_at",
        "updated_at"
    ]

    list_display_links = [
        "id",
        "title"
    ]


class FoodImageAdmin(admin.ModelAdmin):
    list_display = [
        "get_image_tag",
        "id",
        "title",
        "created_at",
        "updated_at"
    ]

    list_display_links = [
        "get_image_tag",
        "id",
        "title"
    ]

    readonly_fields = [
        "get_image_tag",
        "get_image_tag_link",
        "get_image_url"
    ]

    fields = [
        "title",
        "image",
        "get_image_tag_link"

    ]



class FoodItemAdmin(admin.ModelAdmin):
    list_display = [
        "get_image_tag",
        "id",
        "title",
        "price",
        "published",
        "get_categories_str",
        "created_at",
        "updated_at"
    ]

    list_display_links = [
        "get_image_tag",
        "id",
        "title"
    ]

    list_editable = [
        "published"
    ]

    readonly_fields = [
        "get_image_tag",
        "get_image_tag_link",
        "get_image_url"
    ]

    fields = [
        "title",
        "description",
        "price",
        "categories",
        "image",
        "get_image_tag_link",
        "published"
    ]

    raw_id_fields = [
        "image"
    ]



admin.site.register(Category, CategoryAdmin)
admin.site.register(FoodImage, FoodImageAdmin)
admin.site.register(FoodItem, FoodItemAdmin)

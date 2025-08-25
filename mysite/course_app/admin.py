from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import UserProfile, Course, Category, ImageProduct, ReviewProduct, Rating


class ImageProductInline(admin.TabularInline):
    model = ImageProduct
    extra = 1


@admin.register(Course)
class CourseAdmin(TranslationAdmin):
    inlines = [ImageProductInline]

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Category)
class CategoryAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "username", "email", "status", "date_registered")
    search_fields = ("username", "email")


@admin.register(ImageProduct)
class ImageProductAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "image_product")


@admin.register(ReviewProduct)
class ReviewProductAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "product", "created_at")
    search_fields = ("user__username", "product__course_name")


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "product", "stars")
    list_filter = ("stars",)

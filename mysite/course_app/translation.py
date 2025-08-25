from .models import Course, Category
from modeltranslation.translator import register, TranslationOptions


@register(Course)
class ProductTranslationOptions(TranslationOptions):
    fields = ('course_name', 'description')


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)

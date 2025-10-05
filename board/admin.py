from django.contrib import admin
from .models import Category, Advertisement, Response, OneTimeCode

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']
    list_display_links = ['name']

class AdvertisementAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['title', 'content']
    readonly_fields = ['created_at', 'updated_at']
    list_display_links = ['title']

class ResponseAdmin(admin.ModelAdmin):
    list_display = ['advertisement', 'author', 'created_at', 'is_accepted']
    list_filter = ['is_accepted', 'created_at']
    search_fields = ['text', 'advertisement__title']
    readonly_fields = ['created_at']
    list_display_links = ['advertisement']

class OneTimeCodeAdmin(admin.ModelAdmin):
    list_display = ['user', 'code', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'code']
    readonly_fields = ['created_at']

# Регистрируем модели с русскими названиями
admin.site.register(Category, CategoryAdmin)
admin.site.register(Advertisement, AdvertisementAdmin)
admin.site.register(Response, ResponseAdmin)
admin.site.register(OneTimeCode, OneTimeCodeAdmin)

# Изменяем заголовок админ-панели
admin.site.site_header = "Панель управления MMORPG Board"
admin.site.site_title = "MMORPG Board"
admin.site.index_title = "Управление сайтом"
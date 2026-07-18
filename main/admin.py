from django import forms
from modeltranslation.admin import TranslationAdmin, admin

from main.models import News, Comment, Activity, Meeting, Tender, GalleryItem, EditableContent, FormRequest, Partner, \
    SliderImage, StaticData, Banner, Result


@admin.register(News)
class NewsAdmin(TranslationAdmin):
    list_display = ('title', 'views', 'date')
    list_filter = ('date',)


@admin.register(Activity)
class ActivityAdmin(TranslationAdmin):
    list_display = ('title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email')


@admin.register(Meeting)
class MeetingAdmin(TranslationAdmin):
    list_display = ('title', 'author', 'date')
    list_filter = ('date', 'author')
    search_fields = ('title', 'author')


@admin.register(Tender)
class TenderAdmin(TranslationAdmin):
    list_display = ('title', 'date')
    list_filter = ('date',)
    search_fields = ('title',)


@admin.register(GalleryItem)
class GalleryItemAdmin(TranslationAdmin):
    list_display = ('title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title',)


@admin.register(Partner)
class PartnerAdmin(TranslationAdmin):
    list_display = ('title', 'sort_order', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title',)
    list_editable = ('sort_order',)
    ordering = ('sort_order', 'title')


@admin.register(Result)
class ResultAdmin(TranslationAdmin):
    list_display = ('title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title',)


@admin.register(SliderImage)
class SliderImageAdmin(TranslationAdmin):
    list_display = ('title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title',)


@admin.register(EditableContent)
class EditableContentAdmin(TranslationAdmin):
    list_display = ('identifier', 'title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('identifier', 'title')

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(FormRequest)
class FormRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'subject')


@admin.register(StaticData)
class StaticDataAdmin(TranslationAdmin):
    list_display = ('name', 'key', 'value_en', 'value_uz')
    list_display_links = None
    search_fields = ('name', 'key', 'value_en', 'value_uz')
    list_per_page = 200
    list_editable = ('name', 'value_en', 'value_uz')

    class Meta:
        css = {
            'all': ('css/admin_extra.css',)
        }

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('name', 'key', 'image')
    list_display_links = None
    search_fields = ('name', 'key')
    list_per_page = 200
    list_editable = ('name', 'image')

    class Meta:
        css = {
            'all': ('css/admin_extra.css',)
        }

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

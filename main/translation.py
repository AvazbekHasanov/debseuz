from modeltranslation.translator import TranslationOptions, register

from main.models import News, Activity, Meeting, Tender, EditableContent, GalleryItem


@register(News)
class NewsTranslationOptions(TranslationOptions):
    fields = ('title', 'content',)


@register(Activity)
class ActivityTranslationOptions(TranslationOptions):
    fields = ('title', 'content',)


@register(Meeting)
class MeetingTranslationOptions(TranslationOptions):
    fields = ('title', 'content', 'description',)


@register(Tender)
class TenderTranslationOptions(TranslationOptions):
    fields = ('title', 'content',)


@register(EditableContent)
class EditableContentTranslationOptions(TranslationOptions):
    fields = ('title', 'content',)


@register(GalleryItem)
class GalleryItemTranslationOptions(TranslationOptions):
    fields = ('title',)

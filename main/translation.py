from modeltranslation.translator import TranslationOptions, register

from main.models import News, Activity, Meeting, Tender, EditableContent, GalleryItem, Partner, SliderImage, StaticData, \
    Result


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


@register(Partner)
class PartnerTranslationOptions(TranslationOptions):
    fields = ('title', 'content',)


@register(Result)
class ResultTranslationOptions(TranslationOptions):
    fields = ('title', 'content',)


@register(SliderImage)
class SliderImageTranslationOptions(TranslationOptions):
    fields = ('title', 'description',)


@register(EditableContent)
class EditableContentTranslationOptions(TranslationOptions):
    fields = ('title', 'content',)


@register(GalleryItem)
class GalleryItemTranslationOptions(TranslationOptions):
    fields = ('title',)


@register(StaticData)
class StaticDataTranslationOptions(TranslationOptions):
    fields = ('value',)

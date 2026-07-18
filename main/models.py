from ckeditor_uploader.fields import RichTextUploadingField
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify

from main.base_model import BaseModel

from django.utils.translation import gettext_lazy as _


class News(BaseModel):
    title = models.CharField(_("Title"), max_length=255)
    content = RichTextUploadingField(_("Content"))
    main_picture = models.ImageField(_("Main Picture"), upload_to='news/')
    views = models.IntegerField(_("Views"), default=0)
    date = models.DateField(_('Date'))

    class Meta(BaseModel.Meta):
        verbose_name = _("News")
        verbose_name_plural = _("News")
        ordering = ['-created_at']

    def __str__(self):
        return self.title[:20]

    def __repr__(self):
        return f"<News (title={self.title!r})>"

    def search_result_data(self):
        return {
            'title': self.title,
            'description': f'{self.content[:100]}...',
            'createdAt': self.created_at,
            'createdAtFormatted': self.created_at.strftime("%d.%m.%Y"),
            'id': self.id,
            'url': slugify(self._meta.verbose_name_plural),
        }

    def get_absolute_url(self):
        return reverse('news-detail', args=[self.pk])


class Comment(BaseModel):
    name = models.CharField(_("Name"), max_length=80)
    email = models.EmailField(_("Email"))
    content = models.TextField(_("Content"))
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, verbose_name=_("Content Type"))
    object_id = models.PositiveIntegerField(_("Object ID"))
    content_object = GenericForeignKey('content_type', 'object_id')

    class Meta(BaseModel.Meta):
        verbose_name = _("Comment")
        verbose_name_plural = _("Comments")
        ordering = ['-created_at']

    def __str__(self):
        return self.content[:20]

    def __repr__(self):
        return f"<Comment (content={self.content!r})>"


class Activity(BaseModel):
    title = models.CharField(_("Title"), max_length=255)
    content = RichTextUploadingField(_("Content"))
    main_picture = models.ImageField(_("Main Picture"), upload_to='activities/')

    class Meta(BaseModel.Meta):
        verbose_name = _("Activity")
        verbose_name_plural = _("Activities")
        ordering = ['-created_at']

    def __str__(self):
        return self.title[:60]

    def __repr__(self):
        return f"<Activity (title={self.title!r})>"


class Meeting(BaseModel):
    title = models.CharField(_("Title"), max_length=255)
    content = RichTextUploadingField(_("Content"))
    description = models.TextField(_("Description"), max_length=510, blank=True, null=True)
    author = models.CharField(_("Author"), max_length=255)
    date = models.DateField(_('Date'))

    class Meta(BaseModel.Meta):
        verbose_name = _("Meeting")
        verbose_name_plural = _("Meetings")
        ordering = ['-created_at']

    def __str__(self):
        return self.title[:60]

    def __repr__(self):
        return f"<Meeting (title={self.title!r})>"

    def search_result_data(self):
        return {
            'title': self.title,
            'description': self.description,
            'createdAt': self.created_at.strftime("%d.%m.%Y"),
            'createdAtFormatted': self.created_at.strftime("%d.%m.%Y"),
            'id': self.id,
            'url': slugify(self._meta.verbose_name_plural),
        }


class Tender(BaseModel):
    title = models.CharField(_("Title"), max_length=255)
    content = RichTextUploadingField(_("Content"))
    date = models.DateField(_('Date'))

    class Meta(BaseModel.Meta):
        verbose_name = _("Tender")
        verbose_name_plural = _("Tenders")
        ordering = ['-created_at']

    def __str__(self):
        return self.title[:60]

    def __repr__(self):
        return f"<Tender (title={self.title!r})>"


class Partner(BaseModel):
    title = models.CharField(_('Title'), max_length=255)
    content = RichTextUploadingField(_('Content'))
    logo = models.ImageField(_('Logo'), upload_to='partner_logos/')
    sort_order = models.PositiveIntegerField(_('Sort Order'), default=0, help_text=_('Lower numbers appear first'))

    class Meta:
        verbose_name = _('Partner')
        verbose_name_plural = _('Partners')
        ordering = ['sort_order', 'title']

    def __str__(self):
        return self.title

    def __repr__(self):
        return f'<Partner (title={self.title})>'


class Result(BaseModel):
    title = models.CharField(_('Title'), max_length=255)
    content = RichTextUploadingField(_('Content'))

    class Meta:
        verbose_name = _('Result')
        verbose_name_plural = _('Result')

    def __str__(self):
        return self.title

    def __repr__(self):
        return f'<Result (title={self.title})>'


class EditableContent(BaseModel):
    identifier = models.SlugField(_("Identifier"))
    title = models.CharField(_("Title"), max_length=255, blank=True, null=True)
    content = RichTextUploadingField(_("Content"))

    class Meta(BaseModel.Meta):
        verbose_name = _("Editable Content")
        verbose_name_plural = _("Editable Content")
        ordering = ['-created_at']

    def __str__(self):
        return f'({self.identifier}) {self.title[:60]}...' if self.title else f'({self.identifier})'

    def __repr__(self):
        return f"<EditableContent (identifier={self.identifier!r})>"


class GalleryItem(BaseModel):
    title = models.CharField(_("Title"), max_length=255)
    picture = models.ImageField(_("Picture"), upload_to='gallery_items/')

    class Meta(BaseModel.Meta):
        verbose_name = _("Gallery Item")
        verbose_name_plural = _("Gallery Items")
        ordering = ['-created_at']

    def __str__(self):
        return self.title[:60]

    def __repr__(self):
        return f"<GalleryItem (title={self.title!r})>"


class FormRequest(BaseModel):
    name = models.CharField(_("Name"), max_length=255)
    email = models.EmailField(_("Email"))
    subject = models.CharField(_("Subject"), max_length=255)
    message = models.TextField(_("Message"))

    class Meta(BaseModel.Meta):
        verbose_name = _("Form Request")
        verbose_name_plural = _("Form Requests")
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} {self.email}'

    def __repr__(self):
        return f"<FormRequest (name={self.name!r}, email={self.email!r})>"


class SliderImage(BaseModel):
    title = models.CharField(_('Title'), max_length=255)
    description = models.TextField(_('Description'))
    picture = models.ImageField(_('Picture'), upload_to='slider_images/')

    class Meta:
        verbose_name = _('Slider Image')
        verbose_name_plural = _('Slider Images')

    def __str__(self):
        return self.title

    def __repr__(self):
        return f"<SliderImage (title={self.title})>"


class StaticData(BaseModel):
    name = models.CharField(_('Name'), max_length=120)
    key = models.CharField(_('Key'), max_length=30, primary_key=True)
    value = models.TextField(_('Value'))

    class Meta:
        verbose_name = _('Static Data entry')
        verbose_name_plural = _('Static Data entries')

    def __str__(self):
        return self.key

    def __repr__(self):
        return f"<StaticData (key={self.key}, name={self.name})"


class Banner(BaseModel):
    name = models.CharField(_('Name'), max_length=120)
    key = models.CharField(_('Key'), max_length=30, primary_key=True)
    image = models.ImageField(_('Image'), upload_to='banners/')

    class Meta:
        verbose_name = _('Banner')
        verbose_name_plural = _('Banners')

    def __str__(self):
        return self.key

    def __repr__(self):
        return f"<Banner (key={self.key}, name={self.name})"

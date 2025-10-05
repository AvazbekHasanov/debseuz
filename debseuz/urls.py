"""
URL configuration for debseuz project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from main.views import index, about_us, news_list, news_detail, comment, activities_list, activity_detail, \
    meeting_detail, meetings_list, tenders_list, tender_detail, partners, contact, results, gallery, search_items, \
    training_center

urlpatterns = i18n_patterns(
    path('admin/', admin.site.urls),

    path('', index, name='index'),

    path('about-us/', about_us, name='about-us'),

    path('news/', news_list, name='news'),
    path('news/<int:article_id>/', news_detail, name='news-detail'),
    path('news/<int:article_id>/comment/', comment, name='comment-article'),

    path('activities/', activities_list, name='activities'),
    path('activities/<int:activity_id>/', activity_detail, name='activities-detail'),

    path('meetings/', meetings_list, name='meetings'),
    path('meetings/<int:meeting_id>/', meeting_detail, name='meetings-detail'),

    path('tenders/', tenders_list, name='tenders'),
    path('tender/<int:tender_id>/', tender_detail, name='tenders-detail'),

    path('partners/', partners, name='partners'),

    path('contact/', contact, name='contact'),

    path('results/', results, name='results'),

    path('training-center/', training_center, name='training-center'),

    path('gallery/', gallery, name='gallery'),

    path('search/', search_items, name='search_items'),
    path(r'ckeditor/', include('ckeditor_uploader.urls')),
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)

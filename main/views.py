from django.apps import apps
from django.contrib.contenttypes.models import ContentType
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404

from main.forms import CommentForm, ContactForm
from main.models import News, Comment, Activity, Meeting, Tender, GalleryItem, EditableContent, Partner, SliderImage, \
    Result
from main.utils import paginate_queryset


def index(request):
    news = News.objects.all().order_by('-created_at')[:6]
    activities = Activity.objects.all().order_by('-created_at')
    meetings = Meeting.objects.all().order_by('-created_at')[:6]
    tenders = Tender.objects.all().order_by('-created_at')[:6]
    gallery = GalleryItem.objects.all().order_by('-created_at')
    partners_list = Partner.objects.all().order_by('-created_at')
    carousel = SliderImage.objects.all().order_by('-created_at')
    context = {
        'news': news,
        'activities': activities,
        'meetings': meetings,
        'tenders': tenders,
        'gallery': gallery,
        'partners': partners_list,
        'carousel': carousel,
    }
    return render(request, 'pages/index.html', context)


def about_us(request):
    project = EditableContent.objects.filter(identifier='project').order_by('-created_at').first()
    context = {
        'project': project,
    }
    return render(request, 'pages/about-us.html', context)


def training_center(request):
    page = EditableContent.objects.filter(identifier='training_center').order_by('-created_at').first()
    context = {
        'page': page,
    }
    return render(request, 'pages/training-center.html', context)


# News

def news_list(request):
    # Pass these variables into context, and pagination will be automatically generated
    news = News.objects.all().order_by('-date')
    current_page_number = int(request.GET.get("page", 1))
    page_obj, current_page_number = paginate_queryset(news, current_page_number, 6)
    context = {
        "page_obj": page_obj,
        "current_page_number": current_page_number,
    }
    return render(request, 'pages/news/news_list.html', context)


def news_detail(request, article_id):
    news = get_object_or_404(News, id=article_id)
    news.views += 1
    news.save(update_fields=['views'])
    comments = Comment.objects.filter(
        content_type=ContentType.objects.get_for_model(news),
        object_id=news.id
    ).order_by('-created_at')
    comment_form = CommentForm()
    context = {'news': news,
               'comments': comments,
               'comment_form': comment_form}
    return render(request, 'pages/news/news_detail.html', context)


def comment(request, article_id):
    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            # Assign the current news to the comment
            new_comment.content_type = ContentType.objects.get_for_model(News)
            new_comment.object_id = article_id
            # Save the comment to the database
            new_comment.save()

    return redirect('news-detail', article_id)


# Activities
def activities_list(request):
    activities = Activity.objects.all().order_by('-created_at')
    current_page_number = int(request.GET.get("page", 1))
    page_obj, current_page_number = paginate_queryset(activities, current_page_number, 6)
    context = {
        "page_obj": page_obj,
        "current_page_number": current_page_number,
    }
    return render(request, 'pages/activities/activities-list.html', context)


def activity_detail(request, activity_id):
    activity = get_object_or_404(Activity, id=activity_id)
    context = {
        'activity': activity,
    }
    return render(request, 'pages/activities/activity-detail.html', context)


# Meetings

def meetings_list(request):
    meetings = Meeting.objects.all().order_by('-date')
    current_page_number = int(request.GET.get("page", 1))
    page_obj, current_page_number = paginate_queryset(meetings, current_page_number, 6)
    context = {
        "page_obj": page_obj,
        "current_page_number": current_page_number,
    }
    return render(request, 'pages/meetings/meetings-list.html', context)


def meeting_detail(request, meeting_id):
    meeting = get_object_or_404(Meeting, id=meeting_id)
    context = {
        'meeting': meeting,
    }
    return render(request, 'pages/meetings/meeting-detail.html', context)


# Tenders

def tenders_list(request):
    tenders = Tender.objects.all().order_by('-date')
    current_page_number = int(request.GET.get("page", 1))
    page_obj, current_page_number = paginate_queryset(tenders, current_page_number, 6)
    context = {
        "page_obj": page_obj,
        "current_page_number": current_page_number,
    }
    return render(request, 'pages/tenders/tenders-list.html', context)


def tender_detail(request, tender_id):
    tender = get_object_or_404(Tender, id=tender_id)
    context = {
        'tender': tender,
    }
    return render(request, 'pages/tenders/tender-detail.html', context)


# Partners
def partners(request):
    partners_list = Partner.objects.all().order_by('-sort_order')
    context = {
        'partners': partners_list
    }
    return render(request, 'pages/partners.html', context)


# Contact
def contact(request):
    if request.method == 'POST':
        contact_form = ContactForm(data=request.POST)
        if contact_form.is_valid():
            contact_form.save()
            return redirect('contact')

    return render(request, 'pages/contact.html')


# Results
def results(request):
    results_list = Result.objects.all().order_by('-created_at')
    context = {
        'results': results_list
    }
    return render(request, 'pages/results.html', context)


def gallery(request):
    # Pass these variables into context, and pagination will be automatically generated
    gallery = GalleryItem.objects.all().order_by('-created_at')
    current_page_number = int(request.GET.get("page", 1))
    page_obj, current_page_number = paginate_queryset(gallery, current_page_number, 6)
    context = {
        "page_obj": page_obj,
        "current_page_number": current_page_number,
    }
    return render(request, 'pages/gallery/gallery.html', context)


def search_items(request):
    if request.method == 'POST':
        search_query = request.POST.get('search', '').strip()
        if not search_query:
            return JsonResponse({'error': 'No search query provided'}, status=400)

        models_to_search = [apps.get_model('main', 'News'),
                            apps.get_model('main', 'Meeting')]
        result = []
        for model in models_to_search:
            model_results = model.objects.filter(
                Q(title__icontains=search_query) | Q(content__icontains=search_query))
            result.extend(model_results)
        data = [item.search_result_data() for item in result]
        return JsonResponse({'results': data})

    return JsonResponse({'error': 'Invalid request method'}, status=405)

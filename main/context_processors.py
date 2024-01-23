from main.models import StaticData, Banner


def static_context(request):
    static_data = {item.key: item
                   for item in StaticData.objects.all()}

    banners = {item.key: item
               for item in Banner.objects.all()}

    context = {
        'static_data': static_data,
        'banners': banners
    }
    return context

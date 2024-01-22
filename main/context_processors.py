from main.models import StaticData


def static_data(request):
    data = {item.key: item
            for item in StaticData.objects.all()}

    context = {
        'static_data': data
    }
    return context

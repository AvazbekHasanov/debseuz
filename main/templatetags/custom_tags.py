from django import template
from django.utils import translation

from main.forms import SearchForm

register = template.Library()


@register.filter(name='format_name')
def format_name(full_name):
    parts = full_name.split()
    if len(parts) > 1:
        return f"{parts[0]} {parts[1][0]}."
    return full_name


@register.simple_tag(takes_context=True)
def switch_language_url(context, lang_code):
    request = context['request']
    current_lang = translation.get_language()
    path = request.path
    url_parts = path.split('/')
    if current_lang in url_parts:
        url_parts[url_parts.index(current_lang)] = lang_code
    else:
        url_parts.insert(1, lang_code)
    new_url = '/'.join(url_parts)
    return new_url


@register.inclusion_tag('../templates/chunks/search_bar.html')
def search_bar():
    form = SearchForm()
    return {'form': form}

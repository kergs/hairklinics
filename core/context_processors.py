from django.conf import settings


def site_links(request):
    return {'MAIN_SITE_URL': settings.MAIN_SITE_URL}
from django.urls import path
from .core.image import get_png
from .views import generator_view
from .core.file import check_for_file, download, save_custom_client
from .core.actions import update_github_run, create_github_run


urlpatterns = [
    path('', generator_view, name='home'),
    path('png/<str:uuid_str>/<str:filename>', get_png, name='get_png'),
    path('generator', generator_view, name='generator'),
    path('check_for_file', check_for_file, name='check_for_file'),
    path('download', download, name='download'),
    path('save_custom_client', save_custom_client, name='save_custom_client'),
    path('updategh', update_github_run, name='updategh'),
    path('creategh', create_github_run, name='creategh'),

]

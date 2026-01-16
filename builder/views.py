import logging
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from .forms import GenerateForm
from .core.services import handle_generator_request

logger = logging.getLogger(__name__)

@require_http_methods(["GET", "POST"])
def generator_view(request):
    if request.method == 'GET':
        form = GenerateForm()
        return render(request, 'generator.html', {'form': form})

    logger.info("Received POST request to /generator")
    form = GenerateForm(request.POST, request.FILES)

    if not form.is_valid():
        logger.warning("Form validation failed")
        return JsonResponse({"error": "Invalid form data"}, status=400)

    try:
        result = handle_generator_request(form.cleaned_data)
        result['status'] = "" 
        return render(request, 'waiting.html', result)
    except Exception as e:
        logger.exception("Failed to process request in services.py")
        return JsonResponse({"error": "Failed to trigger build"}, status=500)

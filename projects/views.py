from django.core.paginator import Paginator
from django.shortcuts import render

from .models import Project


def project_list(request):
    projects = Project.objects.all()
    paginator = Paginator(projects, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'projects': projects,
        'page_obj': page_obj,
    }

    return render(request, 'projects/project_list.html', context)

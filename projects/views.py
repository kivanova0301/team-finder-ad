from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.http import JsonResponse

from .forms import ProjectForm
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


def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    can_toggle_participation = (
        request.user.is_authenticated
        and request.user != project.owner
        and (
            project.status == Project.STATUS_OPEN
            or project.participants.filter(pk=request.user.pk).exists()
        )
    )

    context = {
        'project': project,
        'can_toggle_participation': can_toggle_participation,
    }

    return render(request, 'projects/project-details.html', context)


@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            project.participants.add(request.user)
            return redirect('projects:project_detail', project.id)
    else:
        form = ProjectForm()

    context = {
        'form': form,
        'is_edit': False,
    }
    return render(request, 'projects/create-project.html', context)


@login_required
def project_edit(request, project_id):
    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user,
    )

    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('projects:project_detail', project.id)
    else:
        form = ProjectForm(instance=project)

    context = {
        'form': form,
        'is_edit': True,
    }
    return render(request, 'projects/create-project.html', context)


@login_required
@require_POST
def project_complete(request, project_id):
    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user,
    )
    project.status = Project.STATUS_CLOSED
    project.save(update_fields=['status'])

    return JsonResponse({'status': 'ok'})


@login_required
@require_POST
def project_participate(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if request.user == project.owner:
        return JsonResponse({'status': 'error'}, status=403)

    if request.user in project.participants.all():
        project.participants.remove(request.user)
        participant = False
    elif project.status == Project.STATUS_OPEN:
        project.participants.add(request.user)
        participant = True
    else:
        return JsonResponse({'status': 'error'}, status=400)

    return JsonResponse({
        'status': 'ok',
        'participant': participant,
    })

@login_required
def favorite_projects(request):
    projects = request.user.favorites.all()

    context = {
        'projects': projects,
    }

    return render(request, 'projects/favorite_projects.html', context)


@login_required
@require_POST
def project_toggle_favorite(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if request.user.favorites.filter(id=project.id).exists():
        request.user.favorites.remove(project)
        favorite = False
    else:
        request.user.favorites.add(project)
        favorite = True

    return JsonResponse({
        'status': 'ok',
        'favorite': favorite,
    })

from django.shortcuts import redirect, render, get_object_or_404
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

from .forms import RegistrationForm, ProfileEditForm
from .models import User


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users:login')
    else:
        form = RegistrationForm()

    return render(request, 'users/register.html', {'form': form})


def participants_list(request):
    participants = User.objects.filter(
        is_active=True
    ).order_by('id')

    paginator = Paginator(participants, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
    }

    return render(request, 'users/participants.html', context)


def user_detail(request, user_id):
    user = get_object_or_404(User, id=user_id, is_active=True)

    context = {
        'user': user,
    }

    return render(request, 'users/user-details.html', context)


@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = ProfileEditForm(
            request.POST,
            request.FILES,
            instance=request.user,
        )

        if form.is_valid():
            form.save()
            return redirect(
                'users:user_detail',
                user_id=request.user.id,
            )
    else:
        form = ProfileEditForm(instance=request.user)

    return render(
        request,
        'users/edit_profile.html',
        {'form': form},
    )

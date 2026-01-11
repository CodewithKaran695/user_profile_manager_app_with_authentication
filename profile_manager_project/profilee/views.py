from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .forms import Profile_edit_form
# Create your views here.
@login_required
def profile_view(request):
    profile = request.user.profile

    context = {
        'profile':profile
    }

    return render(request,'profile_view.html',context)


@login_required
def profile_edit(request):
    profile = request.user.profile

    if request.method == "POST":
        form = Profile_edit_form(request.POST,request.FILES,instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profilee:profile_view')

    else:
        form = Profile_edit_form(instance=profile)
    return render(request,'profile_edit.html',{'form':form})
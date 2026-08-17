from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import WorkForm
from .models import Work

#add new work
@login_required
def work_new(request):
    
    if request.method == "POST":
        if request.user.account_type == "DESIGNER":
            form = WorkForm(request.POST, request.FILES)

            if form.is_valid():
                work = form.save(commit=False)
                work.owner = request.user
                work.save()

                return redirect("dashboard") #TO DO - should be redirected to detail or list later
        else:
            return redirect("dashboard")
    else:
        form = WorkForm()
    
    return render(request, "works/work_new.html", {"form": form})

#work detail
@login_required
def work_detail(request, pk):

    work = Work.objects.get(pk=pk)

    return render(request, "works/work_detail.html", {"work": work})

#public view for work detail
@login_required
def public_work_detail(request, pk):

    work = Work.objects.get(pk=pk)

    return render(request, "works/public_work_detail.html", {"work": work})

#work edit
@login_required
def work_edit(request, pk):

    work, created = Work.objects.get_or_create(pk=pk)

    if request.method == "POST":
        form = WorkForm(request.POST, request.FILES, instance=work)

        if form.is_valid():
            form.save()

            return redirect("work_detail", work.pk)

    else:
        form = WorkForm(instance=work)

    return render(request, "works/work_edit.html", {"form": form, "work": work})

#work list
@login_required
def works(request):

    works = Work.objects.filter(owner=request.user)

    return render(request, "works/work_list.html", {"works": works})


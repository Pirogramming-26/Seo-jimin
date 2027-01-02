from django.conf import settings
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required  
from django.db.models import Count                         
from django.shortcuts import get_object_or_404, redirect, render 
from django.views.decorators.http import require_POST      
from .forms import DevToolForm, IdeaForm
from .models import DevTool, Idea, IdeaStar


def idea_list(request):                                    
    sort = request.GET.get("sort", "latest")               
    qs = Idea.objects.select_related("devtool").annotate(star_count=Count("stars"))  

    if sort == "stars":                                    
        qs = qs.order_by("-star_count", "-created_at")
    elif sort == "name":                                  
        qs = qs.order_by("title")
    elif sort == "oldest":                             
        qs = qs.order_by("created_at")
    else:                                                
        qs = qs.order_by("-created_at")

    starred_ids = set()                                    
    if request.user.is_authenticated:
        starred_ids = set(
            IdeaStar.objects.filter(user=request.user).values_list("idea_id", flat=True)
        )

    return render(
    request,
    "ideas/idea_list.html",
    {"ideas": qs, "sort": sort, "starred_ids": starred_ids},
)

@login_required                                            
def idea_create(request):                              
    if request.method == "POST":
        form = IdeaForm(request.POST, request.FILES)       
        if form.is_valid():
            idea = form.save()
            return redirect("ideas:idea_detail", pk=idea.pk)  
    else:
        form = IdeaForm()
    return render(request, "ideas/idea_form.html", {"form": form, "mode": "create"})


def idea_detail(request, pk):                            
    idea = get_object_or_404(Idea.objects.select_related("devtool"), pk=pk)
    is_starred = False
    if request.user.is_authenticated:                     
        is_starred = IdeaStar.objects.filter(user=request.user, idea=idea).exists()
    star_count = idea.stars.count()                       
    return render(
        request,
        "ideas/idea_detail.html",
        {"idea": idea, "is_starred": is_starred, "star_count": star_count},
    )


@login_required                                           
def idea_update(request, pk):                             
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == "POST":
        form = IdeaForm(request.POST, request.FILES, instance=idea)
        if form.is_valid():
            idea = form.save()
            return redirect("ideas:idea_detail", pk=idea.pk) 
    else:
        form = IdeaForm(instance=idea)                    
    return render(request, "ideas/idea_form.html", {"form": form, "mode": "update"})


@login_required                                            
@require_POST                                             
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    idea.delete()
    return redirect("ideas:idea_list")


@login_required                                            
@require_POST
def toggle_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    star, created = IdeaStar.objects.get_or_create(user=request.user, idea=idea)  
    if not created:                                     
        star.delete()
        starred = False
    else:
        starred = True
    return JsonResponse({"starred": starred, "star_count": idea.stars.count()})  


@login_required                                           
@require_POST
def adjust_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    delta = request.POST.get("delta")                      
    if delta == "up":
        idea.interest += 1
    elif delta == "down":
        idea.interest -= 1
    idea.save(update_fields=["interest"])                  
    return JsonResponse({"interest": idea.interest})       


def devtool_list(request):                              
    devtool = DevTool.objects.order_by("name")
    return render(request, "ideas/devtool_list.html", {"devtool": devtool})


@login_required                                         
def devtool_create(request):
    if request.method == "POST":
        form = DevToolForm(request.POST)
        if form.is_valid():
            tool = form.save()
            return redirect("ideas:devtool_detail", pk=tool.pk) 
    else:
        form = DevToolForm()
    return render(request, "ideas/devtool_form.html", {"form": form, "mode": "create"})


def devtool_detail(request, pk):                        
    tool = get_object_or_404(DevTool, pk=pk)
    related_ideas = tool.ideas.all()                      
    return render(
        request,
        "ideas/devtool_detail.html",
        {"tool": tool, "related_ideas": related_ideas},
    )


@login_required                                           
def devtool_update(request, pk):
    tool = get_object_or_404(DevTool, pk=pk)
    if request.method == "POST":
        form = DevToolForm(request.POST, instance=tool)
        if form.is_valid():
            tool = form.save()
            return redirect("ideas:devtool_detail", pk=tool.pk)  
    else:
        form = DevToolForm(instance=tool)                  
    return render(request, "ideas/devtool_form.html", {"form": form, "mode": "update"})


@login_required                                         
@require_POST
def devtool_delete(request, pk):
    tool = get_object_or_404(DevTool, pk=pk)
    tool.delete()
    return redirect("ideas:devtool_list")


from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect

from .forms import ContactForm
from .models import Project, Skill, Experience


def home(request):
    featured = Project.objects.filter(required=True)[:3]
    return render(request, "portfolio/home.html", {"featured": featured})


def about(request):
    return render(request, "portfolio/about.html")


def projects(request):
    category = request.GET.get("category", "")
    qs = Project.objects.all()
    if category:
        qs = qs.filter(category=category)
    return render(request, "portfolio/projects.html", {
        "projects": qs,
        "category": category,
        "categories": Project.CATEGORY_CHOICES,
    })


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    ordered = list(Project.objects.all())
    idx = ordered.index(project)
    prev_project = ordered[idx - 1] if idx > 0 else None
    next_project = ordered[idx + 1] if idx < len(ordered) - 1 else None
    return render(request, "portfolio/project_detail.html", {
        "project": project,
        "prev_project": prev_project,
        "next_project": next_project,
    })


def skills(request):
    groups = []
    for key, label in Skill.GROUP_CHOICES:
        items = Skill.objects.filter(group=key)
        if items:
            groups.append((label, items))
    return render(request, "portfolio/skills.html", {"groups": groups})


def resume(request):
    return render(request, "portfolio/resume.html", {
        "work": Experience.objects.filter(kind="work"),
        "education": Experience.objects.filter(kind="edu"),
        "leadership": Experience.objects.filter(kind="lead"),
    })


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks, your message was sent. I will get back to you soon.")
            return redirect("portfolio:contact")
    else:
        form = ContactForm()
    return render(request, "portfolio/contact.html", {"form": form})

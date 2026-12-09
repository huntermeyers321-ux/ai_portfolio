from django.db import models
from django.urls import reverse


class Project(models.Model):
    """One portfolio project. Each required course project gets one row and its own detail page."""

    CATEGORY_CHOICES = [
        ("ai", "AI Tools & Agents"),
        ("ml", "Machine Learning"),
        ("web", "Web Development (Django)"),
        ("media", "Generative Media"),
    ]

    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default="ai")
    summary = models.CharField("One-sentence summary", max_length=300)
    business_problem = models.TextField()
    tools_used = models.CharField(max_length=300, help_text="Comma-separated list")
    key_features = models.TextField(help_text="One feature per line")
    role = models.TextField("My role / contribution")
    challenge = models.TextField("Biggest challenge")
    lessons_learned = models.TextField("What I learned")
    image = models.CharField(
        max_length=200, blank=True,
        help_text="Path under static/, e.g. portfolio/img/chatbot.png",
    )
    image_caption = models.CharField(max_length=200, blank=True)
    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)
    demo_label = models.CharField(max_length=60, blank=True, default="Live demo")
    required = models.BooleanField(default=True, help_text="One of the six required course projects")
    order = models.PositiveIntegerField(default=0)
    completed = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("portfolio:project_detail", args=[self.slug])

    def tools_list(self):
        return [t.strip() for t in self.tools_used.split(",") if t.strip()]

    def features_list(self):
        return [f.strip() for f in self.key_features.splitlines() if f.strip()]


class Skill(models.Model):
    GROUP_CHOICES = [
        ("ai", "AI & Automation"),
        ("code", "Programming & Web"),
        ("data", "Data & Machine Learning"),
        ("biz", "Business & Sales"),
    ]
    name = models.CharField(max_length=80)
    group = models.CharField(max_length=10, choices=GROUP_CHOICES)
    level = models.PositiveSmallIntegerField(default=3, help_text="1 to 5")
    note = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["group", "order", "name"]

    def __str__(self):
        return self.name


class Experience(models.Model):
    KIND_CHOICES = [("work", "Work"), ("edu", "Education"), ("lead", "Leadership")]
    kind = models.CharField(max_length=5, choices=KIND_CHOICES, default="work")
    title = models.CharField(max_length=120)
    organization = models.CharField(max_length=120)
    location = models.CharField(max_length=80, blank=True)
    start = models.CharField(max_length=20)
    end = models.CharField(max_length=20, blank=True, default="Present")
    bullets = models.TextField(help_text="One bullet per line")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["kind", "order"]

    def __str__(self):
        return f"{self.title} - {self.organization}"

    def bullets_list(self):
        return [b.strip() for b in self.bullets.splitlines() if b.strip()]


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150, blank=True)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-sent_at"]

    def __str__(self):
        return f"{self.name}: {self.subject or self.message[:30]}"

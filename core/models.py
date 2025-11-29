from django.db import models

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class HomeSection(TimeStampedModel):
    SECTION_TYPES = [
        ("HERO", "Hero"),
        ("INFO", "Info"),
        ("CTA", "Call to Action"),
        ("HIGHLIGHT", "Highlight"),
    ]

    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=255, blank=True)
    content_html = models.TextField(blank=True, help_text="You can use HTML here.")
    background_image_url = models.URLField(blank=True, help_text="Optional fallback URL if no uploaded image.")
    background_image = models.ImageField(upload_to="home_sections/", blank=True, null=True)
    section_type = models.CharField(max_length=20, choices=SECTION_TYPES, default="INFO")
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.title} ({self.section_type})"

    @property
    def bg_image(self):
        if self.background_image:
            return self.background_image.url
        return self.background_image_url

class Service(TimeStampedModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    short_description = models.CharField(max_length=255, blank=True)
    body = models.TextField(blank=True, help_text="Rich text / HTML content.")
    image_url = models.URLField(blank=True, help_text="Optional fallback URL if no uploaded image.")
    image = models.ImageField(upload_to="services/", blank=True, null=True)
    website_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title

    @property
    def card_image(self):
        if self.image:
            return self.image.url
        return self.image_url

class ProgramPillar(TimeStampedModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    short_description = models.CharField(max_length=255, blank=True)
    body = models.TextField(blank=True, help_text="Rich text / HTML content.")
    image_url = models.URLField(blank=True, help_text="Optional fallback URL if no uploaded image.")
    image = models.ImageField(upload_to="pillars/", blank=True, null=True)
    website_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title

    @property
    def card_image(self):
        if self.image:
            return self.image.url
        return self.image_url

class ContactMessage(TimeStampedModel):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    message = models.TextField()

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} <{self.email}>"

from django.db import models

# Create your models here.
class ContactMessage(models.Model):
    """Every message from the contact form, saved so nothing is lost even if Gmail fails."""

    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150, blank=True)
    message = models.TextField(max_length=3000)
    created_at = models.DateTimeField(auto_now_add=True)
    emailed = models.BooleanField(default=False, help_text="Was it also sent to your Gmail?")

    class Meta:
        ordering = ["-created_at"]  # newest first

    def __str__(self):
        return f"{self.name} - {self.subject or 'No subject'}"

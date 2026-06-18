from django.db import models
from django.contrib.auth.models import User

# 1. வீடியோ போடும் கிரியேட்டரின் சேனல் (Channel Model)
class Channel(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    channel_name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    subscribers = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.channel_name

# 2. வீடியோக்களை சேமிக்க (Video Model)
class Video(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    video_file = models.FileField(upload_to='videos/')       # வீடியோ ஃபைல் சேமிக்க
    thumbnail = models.ImageField(upload_to='thumbnails/')   # வீடியோ தம்ப்நெயில் படம்
    views = models.IntegerField(default=0)
    uploaded_by = models.ForeignKey(Channel, on_delete=models.CASCADE, related_name='videos')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# 3. வீடியோக்களின் கீழ் வரும் கமெண்ட்கள் (Comment Model)
class Comment(models.Model):
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.video.title}"
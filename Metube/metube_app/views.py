from django.shortcuts import render, get_object_or_404, redirect
from .models import Video, Comment

def home_feed(request):
    videos = Video.objects.all().order_by('-uploaded_at')
    return render(request, 'metube_app/home.html', {'videos': videos})

def video_detail(request, pk):
    video = get_object_or_404(video, pk=pk)
    video.views += 1
    video.save()
    comments = video.comments.all().order_by('-created_at')
    return render(request, 'metube_app/video_detail.html', {'video': video, 'comments': comments})
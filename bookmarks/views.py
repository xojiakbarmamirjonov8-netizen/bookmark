from django.shortcuts import render, redirect, get_object_or_404
from .models import Bookmark, Category
from .forms import BookmarkForm
from django.contrib.auth.decorators import login_required

@login_required
def bookmark_list(request):
    bookmarks = Bookmark.objects.filter(created_by=request.user)
    return render(request, 'bookmarks/list.html', {'bookmarks': bookmarks})

@login_required
def bookmark_create(request):
    form = BookmarkForm(request.POST or None)
    if form.is_valid():
        bookmark = form.save(commit=False)
        bookmark.created_by = request.user
        bookmark.save()
        return redirect('bookmark_list')
    return render(request, 'bookmarks/form.html', {'form': form})
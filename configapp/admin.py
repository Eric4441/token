from django.contrib import admin
from .models import Movie, Actor,CommitMovie

admin.site.register(Actor)
admin.site.register(Movie)
admin.site.register(CommitMovie)
# Register your models here.

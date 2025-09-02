from django.contrib import admin
from django.urls import path
from configapp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path("actor/", ActorApi.as_view()),
    path("actor/<int:pk>/", ActorDetailApi.as_view()),
    path("movies/", MovieApi.as_view(), name="movie-list-create"),
    path("movies/<int:pk>/", MovieDetailApi.as_view(), name="movie-detail"),
    # path("movies/by-year/", MovieByYearApi.as_view(), name="movies-by-year"),
    # path("movies/few-actors/", MoviesWithFewActorsApi.as_view(), name="movies-few-actors"),
    path("commits/", CommitMovieApi.as_view(), name="commit-list-create"),
    path("commits/<int:pk>/", CommitMovieDetailApi.as_view(), name="commit-detail"),
]
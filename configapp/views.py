from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import *
from .models import *
from rest_framework import serializers
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
class ActorApi(APIView):
    @swagger_auto_schema(request_body=ActorSerializers)
    def post(self,request):
        serializer=ActorSerializers(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data,status=status.HTTP_201_CREATED)
    def get(self,request):
        actors = Actor.objects.all()
        serializer=ActorSerializers(actors,many=True)
        return Response(data=serializer.data,status=status.HTTP_200_OK)
class ActorDetailApi(APIView):
    def get(self,request,pk):
        actor=get_object_or_404(Actor,pk=pk)
        serializer = ActorSerializers(actor)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    def put(self,request,pk):
        actor = get_object_or_404(Actor, pk=pk)
        serializer=ActorSerializers(actor,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data,status=status.HTTP_201_CREATED)

class MovieApi(APIView):
    @swagger_auto_schema(request_body=MovieSerializer)
    def post(self, request):
        serializer = MovieSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get(self, request):
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
class MovieDetailApi(APIView):
    def get(self, request, pk):
        movie = get_object_or_404(Movie, pk=pk)
        serializer = MovieSerializer(movie)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        movie = get_object_or_404(Movie, pk=pk)
        serializer = MovieSerializer(movie, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        movie = get_object_or_404(Movie, pk=pk)
        movie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
# class MovieByYearApi(APIView):
#     def get(self, request):
#         years = request.query_params.getlist("year")  # ?year=2010&year=2020
#
#         if len(years) == 1:
#             movies = Movie.objects.filter(year=years[0])
#         elif len(years) == 2:
#             movies = Movie.objects.filter(year__range=(years[0], years[1]))
#         else:
#             return Response({"error": "1 yoki 2 ta yil berilishi kerak"}, status=400)
#
#         serializer = MovieSerializer(movies, many=True)
#         return Response(serializer.data)
# class MoviesWithFewActorsApi(APIView):
#     def get(self, request):
#         movies = Movie.objects.all()
#         filtered = [m for m in movies if m.actor.count() < 3]
#         serializer = MovieSerializer(filtered, many=True)
#         return Response(serializer.data)

# Create your views here.
class CommitMovieApi(APIView):
    @swagger_auto_schema(request_body=CommitMovieSerializer)
    def post(self, request):
        serializer = CommitMovieSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get(self, request):
        commits = CommitMovie.objects.all()
        serializer = CommitMovieSerializer(commits, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CommitMovieDetailApi(APIView):
    def get(self, request, pk):
        commit = get_object_or_404(CommitMovie, pk=pk)
        serializer = CommitMovieSerializer(commit)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(request_body=CommitMovieSerializer)
    def put(self, request, pk):
        commit = get_object_or_404(CommitMovie, pk=pk)
        serializer = CommitMovieSerializer(commit, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        commit = get_object_or_404(CommitMovie, pk=pk)
        commit.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
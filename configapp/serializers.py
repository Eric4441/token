from rest_framework import serializers
from .models import *

class ActorSerializers(serializers.ModelSerializer):
    class Meta:
        model=Actor
        fields='__all__'

class MovieSerializer(serializers.ModelSerializer):
    # Actorlarni id orqali kiritish uchun
    actor = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Actor.objects.all()
    )

    class Meta:
        model = Movie
        fields = "__all__"

class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = "__all__"


class MovieSerializer(serializers.ModelSerializer):
    actors = ActorSerializer(many=True, read_only=True)
    actor_ids = serializers.PrimaryKeyRelatedField(
        queryset=Actor.objects.all(), many=True, write_only=True, source="actor"
    )

    class Meta:
        model = Movie
        fields = ["id", "name", "year", "genre", "photo", "actors", "actor_ids"]
class CommitMovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommitMovie
        fields = "__all__"
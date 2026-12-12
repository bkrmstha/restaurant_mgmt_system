from rest_framework import serializers

from rms.models import Category

class CategorySerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField()

    def create(self, validated_data):
        Category.objects.create(**validated_data) #or
        # Category.objects.create(name =validated_data.get('name'))
        return Category

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        return instance
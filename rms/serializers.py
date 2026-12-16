from rest_framework import serializers

from rms.models import Category

# Model Serializer
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        # fields = "__all__" #category model ko sabai field lai serialize gardine vayo
        fields = ['name'] #name lai matra serialize garna paryo vane, if id then place id
        # exclude = ['id'] #fields to be excluded from api, fields are not serialized

    # def create(): #override existing create method
        #additional feature add garnu parema


# class CategorySerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     name = serializers.CharField()

#     def create(self, validated_data):
#         Category.objects.create(**validated_data) #or
#         # Category.objects.create(name =validated_data.get('name'))
#         return Category

#     def update(self, instance, validated_data):
#         instance.name = validated_data.get('name', instance.name)
#         return instance
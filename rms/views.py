# from django.shortcuts import get_object_or_404, render
from rest_framework.response import Response
from rest_framework.decorators import api_view

from .models import *
# from rest_framework.views import APIView
from .serializers import CategorySerializer

# Create your views here.

# 3. Generic APIView
from rest_framework.generics import GenericAPIView
class CategoryGenericView(GenericAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    # lookup_field = 'id'

    def get(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = self.get_serializer()
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

class CategoryDetail(GenericAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    # lookup_field = 'id'

    def get(self, request, pk):
        category = Category.objects.get(pk=pk)
        serializer = CategorySerializer(category)
        return Response(serializer.data)

# # 2. Class based view
# # APIView
# class CategoryView(APIView):
#     def get(self, request):
#         queryset = Category.objects.all()
#         serializer = CategorySerializer(queryset, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = CategorySerializer(data = request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)

# class CategoryDetailView(APIView):
#     def get(self, request, id):
#         category = Category.objects.get(id = id)
#         serializer = CategorySerializer(category)
#         return Response(serializer.data)

#     def put(self, request, id):
#         category = Category.objects.get(id = id)
#         serializer = CategorySerializer(category, data = request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)

#     # def delete(self, request, id):
#     #     category = Category.object.get(id = id)
#     #     items = OrderItem.objectsfilter(menu__category = category).exists()
#     #     if items > 0:
#     #         return Response({"message": "This category can not be deleted. Being refered to menu that exists in Order."})
#     #     category.delete()
#     #     return Response({"message": "Data has been deleted."})
#     def delete(self, request, id):
#         category = get_object_or_404(Category, id=id)

#         items = OrderItem.objects.filter(
#             menu__category=category
#         ).count()
    
#         if items > 0:
#             return Response({
#                 "message": "This category cannot be deleted because it is associated with existing order items."
#             }, status=400)
    
#         category.delete()
    
#         return Response({
#             "message": "Category deleted successfully."
#         }, status=200)
        

# # 1. function based API
# @api_view(['GET', 'POST'])
# def category(request):
#     if request.method == 'GET':
#         queryset = Category.objects.all()
#         # serialization: convert queryset, model instance into json
#         serializer = CategorySerializer(queryset, many=True)
#         return Response(serializer.data)

#     elif request.method == 'POST':
#         #deserialization: convert json format into queryset/model instance
#         CategorySerializer(data = request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)

# @api_view(['GET', 'PUT', 'DELETE'])
# def category_detail(request, id):
#     if request.method == 'GET':
#         category = Category.objects.get(id = id)
#         serializer = CategorySerializer(category)
#         return Response(serializer.data)
# 
#     elif request.method == 'PUT':
#         serializer = CategorySerializer(category, data = request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)
# 
#     elif request.method == 'DELETE':
#         items = OrderItem.objectsfilter(menu__category = category).count()
#         if items > 0:
#             return Response({"message": "This category can not be deleted. Being refered to menu that exists in Order."})
#         category.delete()
#         return Response({"message": "Data has been deleted."})
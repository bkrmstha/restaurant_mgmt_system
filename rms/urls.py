from django.urls import path
from .views import CategoryView, CategoryDetailView
# from .views import category, category_detail

urlpatterns =  [
    # class based api path
    path('category/', CategoryView.as_view()),
    path('category/<id>/', CategoryDetailView.as_view()),

    # # function based api path
    # path('category/', category),
    # path('category/<id>/', category_detail),
]
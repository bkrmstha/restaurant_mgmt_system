from django.urls import path
from .views import CategoryGenericView, CategoryDetail
# from .views import CategoryView, CategoryDetailView
# from .views import category, category_detail

urlpatterns =  [
    # generic api path
    path('category/', CategoryGenericView.as_view()),
    path('category/<pk>/', CategoryDetail.as_view()), #pk ko thau ma id rakhne vaye views.py maa lookup_field = id rakhne

    # # class based api path
    # path('category/', CategoryView.as_view()),
    # path('category/<id>/', CategoryDetailView.as_view()),

    # # function based api path
    # path('category/', category),
    # path('category/<id>/', category_detail),
]
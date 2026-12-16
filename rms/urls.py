from django.urls import path
from rest_framework import routers
from .views import CategoryModelViewSet
# from .views import CategoryViewSet
# from .views import CategoryMixin, CategoryDetailMixin
# from .views import CategoryGenericView, CategoryDetail
# from .views import CategoryView, CategoryDetailView
# from .views import category, category_detail

# #routers: automatic URL define garne vayo, viewset ma matra use huncha
# for viewset
# router = routers.SimpleRouter()
# router.register(r'category', CategoryViewSet, basename = 'category')
#routers: automatic URL define garne vayo, viewset ma matra use huncha

# for modelviewset
router = routers.SimpleRouter()
router.register(r'category', CategoryModelViewSet, basename = 'category')

urlpatterns =  [
    # # viewset
    # path('category/', CategoryViewSet.as_view({'get':'list', 'post': 'create'})),
    # path('category/<pk>/', CategoryViewSet.as_view({'get':'retrieve', 'put':'update', 'patch':'partial_update', 'delete':'destroy'})),

    # # mixin
    # path('category/', CategoryMixin.as_view()),
    # path('category/<pk>/', CategoryDetailMixin.as_view()),

    # # generic api path
    # path('category/', CategoryGenericView.as_view()),
    # path('category/<pk>/', CategoryDetail.as_view()), #pk ko thau ma id rakhne vaye views.py maa lookup_field = id rakhne

    # # class based api path
    # path('category/', CategoryView.as_view()),
    # path('category/<id>/', CategoryDetailView.as_view()),

    # # function based api path
    # path('category/', category),
    # path('category/<id>/', category_detail),
] + router.urls
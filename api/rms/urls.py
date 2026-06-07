from django.urls import path, include
from .views import *
from rest_framework import routers

router = routers.DefaultRouter()
router.register('category', CategoryModelViewSet, basename = 'category')
router.register('menu', MenuModelViewSet, basename = 'menu')
urlpatterns = [ 
    # path('category/',CategoryModelViewSet.as_view({'get': 'list', 'post': 'create'})),
    # path('category/<pk>/', CategoryModelViewSet.as_view({'get': 'retrieve', 'put' : 'update', 'delete': 'destroy'})),
    ] + router.urls




# path('category',CategoryViewset.as_view({'get': 'list', 'post': 'create'})),
# path('category/<pk>/', CategoryDetailView.as_view({'get': 'retrieve'})),
    
#path('category', category)
#path('category/<id>/', category_detail),
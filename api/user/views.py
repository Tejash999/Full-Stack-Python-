from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response 
from django.contrib.auth import authenticate 
from rest_framework.authtoken.models import Token
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample
from drf_spectacular.types import OpenApiTypes

# Create your views here.

class UserAPIView(APIView):
     @extend_schema(
        parameters=[
            OpenApiParameter(name='username', description='Username of the user', type=OpenApiTypes.STR),
            OpenApiParameter(name='password', description='Password of the user', type=OpenApiTypes.STR),
          ],
        )
     def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        if username == '' or password =='':
            return Response({'error': 'Username and password are required.'}, status=400)
        user = authenticate(username=username, password=password) #User.objects.filter(username = username, password = password) 
        if user:
           token,_ = Token.objects.get_or_create(user=user)
           print(token)
           return Response({"token":token.key, "username": username}, status=201)
        else:
            return Response({"detail": "Invalid User"})
        
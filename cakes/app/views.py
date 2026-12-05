from django.shortcuts import render

from rest_framework.response import Response

from rest_framework.views import APIView

from .serializers import CakeSerializer

from .models import Cake

from .serializers import CategorySerializer

from .models import Category

from rest_framework.authentication import BasicAuthentication , SessionAuthentication , TokenAuthentication

from rest_framework.permissions import IsAdminUser , IsAuthenticated , AllowAny , IsAuthenticatedOrReadOnly

from authentication.permissions import IsAdmin,IsUser

from rest_framework_simplejwt.authentication import JWTAuthentication



# Create your views here.
class CakeListCreteView(APIView):

    serializer = CakeSerializer

    # authentication_classes = [BasicAuthentication]
    # authentication_classes = [TokenAuthentication]
    authentication_classes = [JWTAuthentication]

    # permission_classes = [IsAuthenticatedOrReadOnly]

    def get_permissions(self):

        permissions=[]

        if self.request.method == 'POST':

            permissions = [IsAdmin]

        return[permission() for permission in permissions]



    def get(self,request,*args,**kwargs):

        cakes = Cake.objects.all()

        serializer = CakeSerializer(cakes , many=True)

        return Response(serializer.data , status=200)

    def post(self,request,*args,**kwargs):

        serializer = CakeSerializer(data = request.data)

        if serializer.is_valid():

            serializer.save()

            data = {'msg':'cake created successfully'}

            return Response(data,status=201)

        return Response(serializer.errors,status=400)

class CakeRetrieveUpdateDestroyView(APIView):
    # authentication_classes=[BasicAuthentication]
    authentication_classes=[JWTAuthentication]

    serializer_class = CakeSerializer

    def get_permissions(self):
            
    
            permissions=[]
    
            if self.request.method in ['PATCH','DELETE']:
    
                permissions = [IsAdmin]
    
            return[permission() for permission in permissions]
    

   

    def get(self,request,*args,**kwargs):

        id = kwargs.get('id')

        cakes = Cake.objects.get(id=id)

        serializer = self.serializer_class(cakes)

        return Response(serializer.data , status=200)

    def patch(self,request,*args,**kwargs):

        id = kwargs.get('id')

        cake = Cake.objects.get(id=id)

        serializer = self.serializer_class(data=request.data , instance=cake , partial=True)

        if serializer.is_valid():

            serializer.save()


            data = {'msg':'cake updated successfully'}

            return Response(data,status=200)

        return Response(serializer.errors,status=400)

    def delete(self,request,*args,**kwargs):
    
        id = kwargs.get('id')

        cake = Cake.objects.get(id=id)

        cake.delete()

        data={'msg':'deleted successfully'}

        return Response(data,status=204)

class CategoryistCreateView(APIView):

    serializer = CategorySerializer

    uthentication_classes = [BasicAuthentication]

    # permission_classes = [IsAuthenticatedOrReadOnly]

    def get_permissions(self):

        permissions=[]

        if self.request.method == 'POST':

            permissions = [IsAdminUser]

        return[permission() for permission in permissions]

    def get(self,request,*args,**kwargs):

        categories = Category.objects.all()

        serializer = CategorySerializer(categories, many=True)

        return Response(serializer.data , status=200)

    def post(self,request,*args,**kwargs):
    
            serializer = CategorySerializer(data = request.data)
    
            if serializer.is_valid():
    
                serializer.save()
    
                data = {'msg':'category created successfully'}
    
                return Response(data,status=201)
    
            return Response(serializer.errors,status=400)

class CategoryRetrieveUpdateDestroyView(APIView):
    authentication_classes=[BasicAuthentication]

    serializer_class = CategorySerializer

    def get_permissions(self):
            
    
            permissions=[]
    
            if self.request.method in ['PATCH','DELETE']:
    
                permissions = [IsAdminUser]
    
            return[permission() for permission in permissions]
    

   

    def get(self,request,*args,**kwargs):

        id = kwargs.get('id')

        categories = Category.objects.get(id=id)

        serializer = self.serializer_class(categories)

        return Response(serializer.data , status=200)

    def patch(self,request,*args,**kwargs):

        id = kwargs.get('id')

        categories = Cake.objects.get(id=id)

        serializer = self.serializer_class(data=request.data , instance=categories , partial=True)

        if serializer.is_valid():

            serializer.save()


            data = {'msg':'category updated successfully'}

            return Response(data,status=200)

        return Response(serializer.errors,status=400)

    def delete(self,request,*args,**kwargs):
    
        id = kwargs.get('id')

        categories = Category.objects.get(id=id)

        categories.delete()

        data={'msg':'deleted successfully'}

        return Response(data,status=204)

    
    

    


    



    



            





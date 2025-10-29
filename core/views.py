from django.http import JsonResponse

def health(request):
    return JsonResponse({ "status": "ok" })

def home(request):
    return JsonResponse({"message": "Bienvenue sur l'API Django!"})


from rest_framework import viewsets
from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer

# CRUD complet pour Product
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by("-created_at")
    serializer_class = ProductSerializer


# CRUD complet pour Category
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by("-created_at")
    serializer_class = CategorySerializer

from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.response import Response
from django.db.models import Avg, Count
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from .models import ( Category,Product,ProductDetail,Tag,ProductImage,ProductVariant,ProductTag,Review
)
from .serializers import  ( CategorySerializer,ProductSerializer,ProductDetailSerializer,TagSerializer,ProductImageSerializer,ProductVariantSerializer,ProductTagSerializer,ReviewSerializer
)


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    filter_backends = [DjangoFilterBackend, SearchFilter]
    
    search_fields = ['name']
    filterset_fields = ['category','tag']
    
    
    
    @action(detail=False,methods=['get'])
    def product_list(self,request):
        queryset = Product.objects.all()
        
        queryset = Product.objects.all().annotate(
        avg_rating= Avg('review__rating'),
        total_reviews = Count('review')
       )
        
        category_id = request.query_params.get('category')
        if category_id:
            queryset = queryset.filter(category__id=category_id)
            
        min_price = request.query_params.get('min_price')
        max_price = request.query_params.get('max_price')
        if min_price and max_price:
            queryset = queryset.filter(price__gte=min_price, price__lte=max_price)    
            
            
    
    
        serializer = ProductSerializer(queryset, many=True)
        return Response(serializer.data)
    
        
        
        
        
        
    
    
    
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    
class ProductDetailViewSet(viewsets.ModelViewSet):
    queryset = ProductDetail.objects.all()
    serializer_class = ProductDetailSerializer    
    
class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    
class ProductImageViewSet(viewsets.ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer    
    
class ProductVariantViewSet(viewsets.ModelViewSet):
    queryset = ProductVariant.objects.all()
    serializer_class = ProductVariantSerializer
    
    
class ProductTagViewSet(viewsets.ModelViewSet):
    queryset = ProductTag.objects.all()
    serializer_class = ProductTagSerializer
    
class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
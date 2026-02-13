from django.shortcuts import render
from .serializers import BlogSerializer
from .models import Blog
from rest_framework import viewsets, status, filters
from rest_framework.response import Response


class BlogView(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title']
    ordering_fields = ['created_at']

    def create(self, request):
        data = request.data

        title = data.get("title")
        if not title:
            return Response({
                "status": False,
                "message": "Titile is required",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        description = data.get("description")
        if not description:
            return Response({
                "status": False,
                "message": "Description is required",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)
        
        author = data.get("author")
        if not author:
            return Response({
                "status": False,
                "message": "Author is required",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = BlogSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()

            return Response({
                "status": True,
                "message": "Blog Created Successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            "status": False,
            "message": serializer.errors,
            "data": None
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def list(self, request):
        blog = self.filter_queryset(self.get_queryset())
        serializer = BlogSerializer(blog, many=True)
        
        return Response({
            "status": True,
            "message": "Blogs are",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def retrieve(self, request, pk=None):
        try:
            blog = Blog.objects.get(pk=pk)
        except Blog.DoesNotExist:
            return Response({
                "status": False,
                "message": "This Blog does not exists",
                "data": None
            }, status=status.HTTP_204_NO_CONTENT)
        
        serializer = BlogSerializer(blog)
        return Response({
            "status": True,
            "message": "Your Blog is",
            "data": serializer.data
        }, status=status.HTTP_200_OK)
    
    def update(self, request, pk=None):
        try:
            blog = Blog.objects.get(pk=pk)
        except Blog.DoesNotExist:
            return Response({
                "status": False,
                "message": "This Blog does not exists",
                "data": None
            }, status=status.HTTP_204_NO_CONTENT)
        
        serializer = BlogSerializer(blog, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "status": True,
                "message": "Blog updated successfully",
                "data": serializer.data
            }, status=status.HTTP_200_OK)
        
    def destroy(self, request, pk=None):
        try:
            blog = Blog.objects.get(pk=pk)
        except Blog.DoesNotExist:
            return Response({
                "status": False,
                "message": "This Blog does not exists",
                "data": None
            }, status=status.HTTP_400_BAD_REQUEST)

        blog.delete()
        return Response({
            "status": True,
            "message": "Blog deleted successfully",
            "data": None
        }, status=status.HTTP_200_OK)        

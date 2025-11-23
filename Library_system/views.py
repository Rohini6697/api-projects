from urllib import response
from rest_framework.decorators import api_view
from rest_framework.response import Response

from django.shortcuts import get_object_or_404, render

from .serializres import BookSerializer

from .models import Book

# Create your views here.
@api_view(['GET'])
def books_list(request):
    book = Book.objects.all()
    serializer = BookSerializer(book, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def add_book(request):
    is_many = isinstance(request.data, list)
    serializer = BookSerializer(data =request.data, many = is_many)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

@api_view(['POST'])
def update_book(request, id):
    student = Book.objects.get(id=id)
    serializer = BookSerializer(instance=student, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(['DELETE'])
def delete_student(request,id):
    student = get_object_or_404(Book,id=id)
    student.delete()
    return Response({"message": "Book deleted successfully"})



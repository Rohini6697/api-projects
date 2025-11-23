from urllib import response
from rest_framework.decorators import api_view
from rest_framework.response import Response

from django.shortcuts import get_object_or_404, render

from .serializres import BookSerializer, MemberSerializer

from .models import Book, Member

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


#---------------------------------------------------------------------------------------------


@api_view(['GET'])
def member_list(request):
    book = Member.objects.all()
    serializer = MemberSerializer(book, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def add_member(request):
    is_many = isinstance(request.data, list)
    serializer = MemberSerializer(data =request.data, many = is_many)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

@api_view(['POST'])
def update_member(request, id):
    student = Member.objects.get(id=id)
    serializer = MemberSerializer(instance=student, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(['DELETE'])
def delete_member(request,id):
    student = get_object_or_404(Member,id=id)
    student.delete()
    return Response({"message": "Member deleted successfully"})
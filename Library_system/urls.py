from django.urls import path
from . import views

urlpatterns = [
    path('api/book/all',views.books_list),
    path('api/book/add',views.add_book),
    path('api/book/update/<int:id>',views.update_book),
    path('api/book/delete',views.delete_student),

    path('api/member/all',views.member_list),
    path('api/member/add',views.add_member),
    path('api/member/update/<int:id>',views.update_member),
    path('api/member/delete',views.delete_member),


]

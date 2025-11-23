from django.urls import path
from . import views

urlpatterns = [
    path('api/all',views.books_list),
    path('api/add',views.add_book),
    path('api/update/<int:id>',views.update_book),
    path('api/delete',views.delete_student),


]

from django.urls import path
from . import views   # ✅ IMPORTANT

urlpatterns = [
    path('', views.view_notes, name='notes_list'), # Keep notes_list as a name for backward compatibility in templates if needed, but point to view_notes
    path('view/', views.view_notes, name='view_notes'),
    path('add/', views.add_note, name='add_note'),
    path('edit/<int:note_id>/', views.edit_note, name='edit_note'),
    path('delete/<int:note_id>/', views.delete_note, name='delete_note'),
]
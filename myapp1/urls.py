from django.urls import path
from .views import (
    VoleyPlayerListView, VoleyPlayerDetailView, VoleyPlayerCreateView, VoleyPlayerUpdateView, VoleyPlayerDeleteView
)

urlpatterns = [
    path('players/', VoleyPlayerListView.as_view(), name='voleyplayerlist-list'),
    path('players/add/', VoleyPlayerCreateView.as_view(), name='voleyplayerlist-add'),
    path('players/<int:pk>/', VoleyPlayerDetailView.as_view(), name='voleyplayerlist-detail'),
    path('players/<int:pk>/edit/', VoleyPlayerUpdateView.as_view(), name='voleyplayerlist-edit'),
    path('players/<int:pk>/delete/', VoleyPlayerDeleteView.as_view(), name='voleyplayerlist-delete'),
]

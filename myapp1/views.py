def index(request):
	a=[1,2,3,4,5]
	b=str(a)
	return HttpResponse(b)

from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import VoleyPlayerList

# List all players
class VoleyPlayerListView(ListView):
	model = VoleyPlayerList
	template_name = 'voleyplayerlist_list.html'

# View player details
class VoleyPlayerDetailView(DetailView):
	model = VoleyPlayerList
	template_name = 'voleyplayerlist_detail.html'

# Create a new player
class VoleyPlayerCreateView(CreateView):
	model = VoleyPlayerList
	fields = ['name', 'date_joined', 'position', 'salary', 'contact_person']
	template_name = 'voleyplayerlist_form.html'
	success_url = reverse_lazy('voleyplayerlist-list')

# Update a player
class VoleyPlayerUpdateView(UpdateView):
	model = VoleyPlayerList
	fields = ['name', 'date_joined', 'position', 'salary', 'contact_person']
	template_name = 'voleyplayerlist_form.html'
	success_url = reverse_lazy('voleyplayerlist-list')

# Delete a player
class VoleyPlayerDeleteView(DeleteView):
	model = VoleyPlayerList
	template_name = 'voleyplayerlist_confirm_delete.html'
	success_url = reverse_lazy('voleyplayerlist-list')

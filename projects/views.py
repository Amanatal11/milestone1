from django.shortcuts import render
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Board

class DashboardView(LoginRequiredMixin, ListView):
    model = Board
    template_name = 'projects/dashboard.html'
    context_object_name = 'boards'

    def get_queryset(self):
        return Board.objects.filter(owner=self.request.user)

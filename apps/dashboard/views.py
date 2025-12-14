from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from apps.parishes.models import Parish, Deanery
from apps.parishioners.models import Parishioner
from apps.finance.models import Donation
from apps.sacraments.models import Sacrament
from django.db.models import Sum
from datetime import date

class DashboardViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['get'])
    def stats(self, request):
        user = request.user
        data = {
            'scope': 'Unknown',
            'parishes_count': 0,
            'faithful_count': 0,
            'new_faithful_month': 0,
            'donations_month': 0,
        }
        
        # Determine Scope and Filter Querysets
        parish_qs = Parish.objects.none()
        faithful_qs = Parishioner.objects.none()
        donation_qs = Donation.objects.none()
        
        is_bishop = user.roles.filter(name='Bishop').exists() or user.is_superuser
        is_dean = user.roles.filter(name='Dean').exists()
        
        if is_bishop:
            data['scope'] = 'Diocese'
            parish_qs = Parish.objects.all()
            faithful_qs = Parishioner.objects.all()
            donation_qs = Donation.objects.all()
        elif is_dean and user.parish and user.parish.deanery:
            data['scope'] = f"Deanery ({user.parish.deanery.name})"
            parish_qs = Parish.objects.filter(deanery=user.parish.deanery)
            faithful_qs = Parishioner.objects.filter(parish__deanery=user.parish.deanery)
            donation_qs = Donation.objects.filter(parish__deanery=user.parish.deanery)
        elif user.parish:
            data['scope'] = f"Parish ({user.parish.name})"
            # Parish priest only sees their parish
            faithful_qs = Parishioner.objects.filter(parish=user.parish)
            donation_qs = Donation.objects.filter(parish=user.parish)
            # Count 1 for their own parish
            data['parishes_count'] = 1
        
        # Calculate Stats
        if is_bishop or is_dean:
            data['parishes_count'] = parish_qs.count()
            
        data['faithful_count'] = faithful_qs.count()
        
        # New this month
        current_month = date.today().month
        data['new_faithful_month'] = faithful_qs.filter(created_at__month=current_month).count() # Assuming created_at exists
        
        # Donations this month (sum)
        donations_sum = donation_qs.filter(received_at__month=current_month).aggregate(Sum('amount'))['amount__sum'] or 0
        data['donations_total'] = donations_sum # Just total for now, or month? User asked for dashboard stats.
        
        return Response(data)

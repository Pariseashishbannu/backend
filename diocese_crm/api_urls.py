
from rest_framework import routers
from apps.users.views import UserViewSet, RoleViewSet
from apps.parishes.views import DioceseViewSet, DeaneryViewSet, ParishViewSet
from apps.sacraments.views import SacramentViewSet
from apps.parishioners.views import ParishionerViewSet
from apps.reports.views import PastoralReportViewSet
from apps.finance.views import DonationViewSet
from apps.dashboard.views import DashboardViewSet
from apps.communications.views import AnnouncementViewSet
from apps.ministries.views import MinistryViewSet

router = routers.DefaultRouter()
router.register(r'dashboard', DashboardViewSet, basename='dashboard')
router.register(r'announcements', AnnouncementViewSet, basename='announcement')
router.register(r'ministries', MinistryViewSet, basename='ministry')
router.register(r'users', UserViewSet)
router.register(r'roles', RoleViewSet)
router.register(r'diocese', DioceseViewSet)
router.register(r'deaneries', DeaneryViewSet)
router.register(r'parishes', ParishViewSet)
router.register(r'sacraments', SacramentViewSet, basename='sacrament')
router.register(r'parishioners', ParishionerViewSet, basename='parishioner')
router.register(r'reports', PastoralReportViewSet, basename='pastoralreport')
router.register(r'donations', DonationViewSet, basename='donation')

urlpatterns = router.urls


from django.core.management.base import BaseCommand
from django.utils import timezone
from apps.parishes.models import Diocese, Deanery, Parish
from apps.parishioners.models import Family, Parishioner
from apps.users.models import User, Role

class Command(BaseCommand):
    help = 'Seeds the database with initial sample data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding data...')
        
        # 1. Create Roles
        priest_role, _ = Role.objects.get_or_create(name='Parish Priest')
        bishop_role, _ = Role.objects.get_or_create(name='Bishop')
        
        # 2. Create Diocese
        diocese, created = Diocese.objects.get_or_create(
            code='DOC',
            defaults={'name': 'Diocese of City'}
        )
        if created:
            self.stdout.write(f'Created Diocese: {diocese.name}')

        # 3. Create Deaneries
        deanery_names = ['North Deanery', 'South Deanery']
        deaneries = []
        for name in deanery_names:
            d, created = Deanery.objects.get_or_create(
                name=name,
                defaults={'diocese': diocese}
            )
            deaneries.append(d)
            if created:
                self.stdout.write(f'Created Deanery: {d.name}')

        # 4. Create Parishes
        parish_data = [
            ('St. Marys Church', deaneries[0], '123 North St'),
            ('St. Josephs Church', deaneries[0], '456 Main Ave'),
            ('Sacred Heart Church', deaneries[1], '789 South Blvd'),
        ]
        
        created_parishes = []
        for name, deanery, address in parish_data:
            p, created = Parish.objects.get_or_create(
                name=name,
                defaults={'deanery': deanery, 'address': address}
            )
            created_parishes.append(p)
            if created:
                self.stdout.write(f'Created Parish: {p.name}')

        # 5. Create Families & Parishioners
        if created_parishes:
            parish = created_parishes[0]
            
            # Family 1
            family1, _ = Family.objects.get_or_create(
                name='Thompson Family',
                defaults={'parish': parish, 'address': '10 Oak Lane'}
            )
            
            p1, _ = Parishioner.objects.get_or_create(
                email='john.thompson@example.com',
                defaults={
                    'first_name': 'John', 'last_name': 'Thompson',
                    'parish': parish, 'family': family1,
                    'dob': '1980-01-15', 'status': 'active'
                }
            )
            p2, _ = Parishioner.objects.get_or_create(
                email='mary.thompson@example.com',
                defaults={
                    'first_name': 'Mary', 'last_name': 'Thompson',
                    'parish': parish, 'family': family1,
                    'dob': '1982-05-20', 'status': 'active'
                }
            )
            
            self.stdout.write(f'Created Family: {family1.name} with members')

        self.stdout.write(self.style.SUCCESS('Successfully seeded database'))

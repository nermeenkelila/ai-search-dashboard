
from app.Repositories.BaseRepository import BaseRepository
from app.Repositories.SqlAdapterRepository import SqlAdapterRepository
from ..models import QueryLogs
from injector import singleton
from .IQueryLogsRepository import IQueryLogsRepository
from django.db.models import Case, When, Value, CharField, Count, F
from django.db.models.functions import TruncDate, TruncHour, ExtractHour, Concat, LPad, ExtractMonth

@singleton
class QueryLogsRepository(BaseRepository, IQueryLogsRepository):
    def __init__(self):
        super().__init__(SqlAdapterRepository(QueryLogs))

    def getTotalSearchesCount(self, data: dict):
        return QueryLogs.objects.filter(**data).aggregate(
            unique_queries= Count('query', distinct=True),
            total_queries= Count('id')
        )
    
    def getZeroResultQueries(self, data: dict):
        return QueryLogs.objects.filter(**data).values('query').distinct().count()
    
    def getTopSearches(self, data: dict, limit: int):
        return QueryLogs.objects.filter(**data).values('query').annotate(
            count = Count('id')
        ).order_by('-count')[:limit]
    
    def getSearchVolumePerDate(self, data: dict):
        
        return QueryLogs.objects.filter(**data).annotate(
            time= TruncDate('created_at')
        ).values('time').annotate(
            count = Count('id', distinct=True)
        ).order_by('time')
    
    def getTotalSearches(self, data: dict):
        return QueryLogs.objects.filter(**data).values('id', 'query', 'num_of_result').annotate(
            count = Count('id')
        ).order_by('id')
    
    def getUniqueSearches(self, data: dict):
        return QueryLogs.objects.filter(**data).values('query').annotate(
            count = Count('id')
        ).order_by('-count')
    
       
    def getSearchVolumePerHour(self, data: dict):
        
        return QueryLogs.objects.filter(**data).annotate(
            hour = TruncHour('created_at'),
            hour_num = ExtractHour('created_at')
        ).annotate(
            time=Case(
                When(hour_num=0, then=Value('12:00 AM')),
                When(hour_num=12, then=Value('12:00 PM')),
                When(hour_num__lt=12, then=Concat(
                    LPad(F('hour_num'), 2, Value('0')),
                    Value(':00 AM')
                )),
                default=Concat(
                    LPad(F('hour_num')-12, 2, Value('0')),
                    Value(':00 PM')
                ),
                output_field=CharField()
            )
        ).values('time').annotate(
            count = Count('id')
        ).order_by('hour')

     
    def getSearchVolumePerMonth(self, data: dict):
        
        return QueryLogs.objects.filter(**data).annotate(
            month_num= ExtractMonth('created_at')
        ).annotate(
            time=Case(
                When(month_num=1, then=Value('Jan')),
                When(month_num=2, then=Value('Feb')),
                When(month_num=3, then=Value('Mar')),
                When(month_num=4, then=Value('Apr')),
                When(month_num=5, then=Value('May')),
                When(month_num=6, then=Value('Jun')),
                When(month_num=7, then=Value('Jul')),
                When(month_num=8, then=Value('Aug')),
                When(month_num=9, then=Value('Sep')),
                When(month_num=10, then=Value('Oct')),
                When(month_num=11, then=Value('Nov')),
                When(month_num=12, then=Value('Dec')),
                output_field=CharField()
            )
        ).values('time').annotate(
            count = Count('id', distinct=True)
        ).order_by('month_num')
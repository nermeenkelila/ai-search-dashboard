
from app.Services.CommonService import CommonService
from ..Repositories.IQueryLogsRepository import IQueryLogsRepository
from injector import inject
from django.http.request import QueryDict
from datetime import datetime, timedelta
from django.utils import timezone
class StatsService:

    @inject
    def __init__(self, repository: IQueryLogsRepository, commonService: CommonService):
        self.repository = repository
        self.commonService = commonService

    def getTotalSearchesCount(self, query_params: QueryDict):
        data = query_params.dict()
        data = self.addFilters(data)
        return self.repository.getTotalSearchesCount(data)
    
    def getZeroResultQueries(self, query_params: QueryDict):
        data = query_params.dict()
        data = self.addFilters(data)
        data['num_of_result'] = 0
        return self.repository.getZeroResultQueries(data)
    
    def addFilters(self, data: dict):
        data.pop('page') if 'page' in data else None
        data.pop('page_size') if 'page_size' in data else None
        data = self.addCategoryFilter(data)
        data = self.addDateFilter(data)
        data = self.commonService.addMultiSelectFilter(data, 'language')
        data = self.commonService.addMultiSelectFilter(data, 'platform')
        data = self.commonService.addMultiSelectFilter(data, 'device')
        data = self.addQueryFilter(data)
        print(f"{data}")  
        return data
    
    def addCategoryFilter(self, data: dict):
        if 'categories' in data:
            categories_ids = data.pop('categories', [])
            id_list = [int(id) for id in categories_ids.split(',') if id.isdigit()]
            data['categories__integration_id__in'] = id_list
        return data
    
    def addDateFilter(self, data: dict):
        today = timezone.now().date()
        if 'range' in data:
            range = data.pop('range')
            match range:
                case 'today':
                    data['created_at__date'] = today
                case 'this_week':
                    start = today - timedelta(days=(today.weekday() - 5) % 7)  # Saturday 
                    data['created_at__gte'] = start
                    data['created_at__lt'] = start + timedelta(days=7)
                case 'this_month':
                    current_month = timezone.now().month
                    data['created_at__month'] = current_month
                case 'this_year':
                    current_year = timezone.now().year
                    data['created_at__year'] = current_year
                case 'this_quarter':
                    current_quarter = (today.month - 1) // 3 + 1
                    start_month = 3 * current_quarter - 2
                    start = today.replace(month=start_month, day=1)
                    end_month = start_month + 2
                    end = today.replace(month=end_month, day=1)
                    end = end.replace(day=28) + timedelta(days=4)  # Advance to next month
                    end = end - timedelta(days=end.day)
                    data['created_at__gte'] = start
                    data['created_at__lt'] = end + timedelta(days=1)

        if 'start_date' in data:
            start_date = data.pop('start_date')
            data['created_at__gte'] = datetime.strptime(start_date, '%Y-%m-%d').date()
        
        if 'end_date' in data:
            end_date = data.pop('end_date')
            data['created_at__lte'] = datetime.strptime(end_date, '%Y-%m-%d').date() + timedelta(days=1)

        return data
    
    def addQueryFilter(self, data: dict):
        if 'query' in data:
            query = data.pop('query')
            data['query__contains'] = query
        return data


from app.Services.CommonService import CommonService
from search.Services.StatsService import StatsService
from ..Repositories.IQueryLogsRepository import IQueryLogsRepository
from injector import inject
from django.http.request import QueryDict
from datetime import datetime, timedelta
from django.utils import timezone

class SearchVolumeService:

    @inject
    def __init__(self, repository: IQueryLogsRepository, stateService: StatsService):
        self.repository = repository
        self.stateService = stateService

    
    def execute(self, query_params: QueryDict):
        data = query_params.dict()
        isSameDay = False
        range = data['range'] if 'range' in data else None
        if 'start_date' in data and 'end_date' in data and data['start_date'] == data['end_date']:
            isSameDay = True 
        data = self.stateService.addFilters(data)
        if isSameDay:
            return self.repository.getSearchVolumePerHour(data)
        if range != None:
            match range:
                case 'today':
                   return self.repository.getSearchVolumePerHour(data)
                case 'this_week':
                    return self.repository.getSearchVolumePerDate(data)
                case 'this_month':
                    return self.repository.getSearchVolumePerDate(data)
                case 'this_year':
                    return self.repository.getSearchVolumePerMonth(data)
                case 'this_quarter':
                    return self.repository.getSearchVolumePerMonth(data)
                
        return self.repository.getSearchVolumePerDate(data)

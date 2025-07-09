
from app.Services.CommonService import CommonService
from ..Repositories.IQueryLogsRepository import IQueryLogsRepository
from injector import inject
from django.http.request import QueryDict
from .StatsService import StatsService
from events.Repositories.IClientInteractionRepository import IClientInteractionRepository
from django.core.paginator import Paginator

class DetailedSearchesService:

    @inject
    def __init__(
        self, repository: IQueryLogsRepository, 
        statsService: StatsService, 
        interactionRepository: IClientInteractionRepository,
        commonService: CommonService
        ):
        self.repository = repository
        self.statsService = statsService
        self.interactionRepository = interactionRepository
        self.commonService = commonService

    def topSearches(self, query_params: QueryDict) -> list:
        data = query_params.dict()
        data = self.statsService.addFilters(data)
        topSearches = self.repository.getTopSearches(data, 20)
        response, paginatedData = self.commonService.pagination(query_params, topSearches)
        results = self.formateResponse(paginatedData)
        response['data'] = results
        return response
    
    def formateResponse(self, paginatedData: Paginator.page, total=False, zero_result=False):
        results = []
        for item in paginatedData:
            item_dict = dict(item)  # Convert QueryDict to regular dict
            item_dict['success_rate'] = self.calculateSuccessRate(item, total, zero_result) #custom total,zero
            results.append(item_dict)
        return results

    
    def calculateSuccessRate(self, item, total, zero_result):
        if item['count'] == 0 or zero_result:
            return 0
        if total:
            countOfclickedQueries = self.interactionRepository.countOfEachClickedQueries(item['id'])
        else:
            countOfclickedQueries = self.interactionRepository.countOfClickedQueries(item['query'])
        return round(countOfclickedQueries / item['count'] * 100)

    
    def totalSearches(self, query_params: QueryDict) -> list:
        data = query_params.dict()
        data = self.statsService.addFilters(data)
        totalSearches = self.repository.getTotalSearches(data)
        response, paginatedData = self.commonService.pagination(query_params, totalSearches)
        results = self.formateResponse(paginatedData, total=True)
        response['data'] = results
        return response
    
    def uniqueSearches(self, query_params: QueryDict) -> list:
        data = query_params.dict()
        data = self.statsService.addFilters(data)
        topSearches = self.repository.getUniqueSearches(data)
        response, paginatedData = self.commonService.pagination(query_params, topSearches)
        results = self.formateResponse(paginatedData)
        response['data'] = results
        return response
    
    def zeroResultSearches(self, query_params: QueryDict) -> list:
        data = query_params.dict()
        data = self.statsService.addFilters(data)
        data['num_of_result'] = 0
        topSearches = self.repository.getUniqueSearches(data)
        response, paginatedData = self.commonService.pagination(query_params, topSearches)
        results = self.formateResponse(paginatedData, zero_result=True)
        response['data'] = results
        return response
        
        

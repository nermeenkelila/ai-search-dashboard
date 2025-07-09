from django.core.paginator import Paginator
from django.db.models.query import QuerySet
from django.http.request import QueryDict

class CommonService:

    def pagination(self, query_params: QueryDict, queryset: QuerySet):
        page_number = query_params.get('page', 1)
        page_size = query_params.get('page_size') or 10
        paginator = Paginator(queryset, page_size)
        paginatedData = paginator.page(page_number)
        response = dict()
        response['count'] = paginator.count
        response['next'] = paginatedData.next_page_number() if paginatedData.has_next() else None
        response['previous'] = paginatedData.previous_page_number() if paginatedData.has_previous() else None,
        return response, paginatedData
    
    def addMultiSelectFilter(self, data: dict, filterName: str):
        if filterName in data:
            filters = data.pop(filterName, [])
            filter_list = [str(filter) for filter in filters.split(',')]
            data[f"{filterName}__in"]= filter_list
        return data
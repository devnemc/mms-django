import math

from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response


class CustomPagination(PageNumberPagination):
    page_size_query_param = 'page_size'

    def get_paginated_response(self, data):
        total_elements = self.page.paginator.count
        page_size = self.get_page_size(self.request)
        total_pages = math.ceil(total_elements / page_size) if page_size else 0
        current_page = self.page.number if hasattr(self.page, 'number') else 1

        return Response({
            "success": True,
            "data": {
                "data": data,
                "currentPage": current_page,
                "totalPages": total_pages,
                "totalElements": total_elements,
                "pageSize": page_size
            },
            "message": "Fetched successfully"
        })

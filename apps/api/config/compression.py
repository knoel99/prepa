from __future__ import annotations

from django.middleware.gzip import GZipMiddleware


class GzipJsonMiddleware(GZipMiddleware):
    def process_response(self, request, response):
        if response.streaming:
            return response
        type_contenu = response.get("Content-Type", "").split(";", 1)[0].strip().lower()
        if type_contenu != "application/json":
            return response
        return super().process_response(request, response)

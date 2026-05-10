import time


class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.time()

        response = self.get_response(request)

        end = time.time()

        print(
            request.method,
            request.path,
            response.status_code,
            f"{(end-start)*1000:.2f} ms"
        )

        return response
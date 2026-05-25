class SecurityHeadersMiddleware:
    """
    Adds Content-Security-Policy and Permissions-Policy response headers.
    CSP allows Bootstrap from cdn.jsdelivr.net (SRI-verified); all other
    content must be same-origin. Permissions-Policy disables browser features
    this app does not use.
    """

    CSP = (
        "default-src 'self'; "
        "script-src 'self' cdn.jsdelivr.net; "
        "style-src 'self' cdn.jsdelivr.net; "
        "img-src 'self' data:; "
        "font-src 'self'; "
        "connect-src 'self'; "
        "object-src 'none'; "
        "frame-ancestors 'none'; "
        "base-uri 'self'; "
        "form-action 'self'"
    )

    PERMISSIONS_POLICY = (
        "camera=(), microphone=(), geolocation=(), "
        "payment=(), usb=(), magnetometer=(), "
        "accelerometer=(), gyroscope=()"
    )

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        response["Content-Security-Policy"] = self.CSP
        response["Permissions-Policy"] = self.PERMISSIONS_POLICY
        return response

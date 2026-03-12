from fastapi import FastAPI
import os
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from app.logic.user.router import router as user_router
from app.logic.client.router import router as client_router
from app.logic.file_manager.router import router as file_router
from app.logic.logs.routes import router as logs_router
from app.logic.license.router import router as license_router
from app.logic.billing_manual.routes import router as manual_router
from app.logic.billing_invoice.routes import router as invoice_router
from app.logic.fee_analysis.routes import router as fees_router
from logic.user.exceptions import AuthenticationError

# CI
origin = os.getenv('WEB_APP_URL', 'https://cfs.exalevel.com')
app = FastAPI()

origins = [
    origin
]
# Add CORS middleware before including any routers
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,              # or ["*"] to allow all (not recommended in prod)
    allow_credentials=True,
    allow_methods=["*"],                # or ["GET", "POST", "OPTIONS"] etc.
    allow_headers=["*"],                # or specific headers
    expose_headers=["Content-Disposition"],
)
app.include_router(user_router, prefix="/users")
app.include_router(client_router, prefix="/clients")
app.include_router(file_router, prefix="/buckets")
app.include_router(logs_router, prefix="/logs")
app.include_router(manual_router, prefix="/billing-manual")
app.include_router(invoice_router, prefix="/billing-invoice")
app.include_router(fees_router, prefix="/fee-analysis")
app.include_router(license_router, prefix="/licenses")

# Global exception handler
@app.exception_handler(AuthenticationError)
async def authentication_error_exception_handler(request, exc: AuthenticationError):
    return JSONResponse(
        status_code = 401,
        content = {"detail": str(exc)},
    )

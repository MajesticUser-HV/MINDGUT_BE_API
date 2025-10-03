# from fastapi import APIRouter, Request
# from fastapi.responses import RedirectResponse, HTMLResponse
# from app.google_calendar import get_flow, save_token  

# router = APIRouter()

# # Redirect user to Google OAuth consent page
# @router.get("/authorize")
# def authorize():
#     flow = get_flow()
#     auth_url, _ = flow.authorization_url(prompt='consent')
#     return RedirectResponse(auth_url)

# # Handle Google OAuth callback
# @router.get("/oauth2callback")
# def oauth2callback(request: Request):
#     flow = get_flow()
#     flow.fetch_token(authorization_response=str(request.url))
#     creds = flow.credentials
#     save_token(creds)
#     return HTMLResponse("Authorization successful. You can now create Meet links.")

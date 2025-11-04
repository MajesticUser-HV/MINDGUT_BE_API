from fastapi import FastAPI
from app.routers import patient
from app.routers import admin
from app.routers import daily_log_router
from app.routers import slot
# from app.oauth_routes import router as oauth_router
from app.database import Base, engine


app = FastAPI(title="MindGut API")

# Async function to create tables
async def init_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Run it at startup
@app.on_event("startup")
async def on_startup():
    await init_tables()

# Include your routers
app.include_router(patient.router)
app.include_router(admin.router)    
app.include_router(daily_log_router.router) 
app.include_router(slot.router)

# app.include_router(oauth_router)



#server
#(.venv) maanya_shekar08@mindgut-api:~/MINDGUT_BE_API$ sudo systemctl restart mindgut
#(.venv) maanya_shekar08@mindgut-api:~/MINDGUT_BE_API$ sudo systemctl status mindgut -n 50 --no-pager
#sudo systemctl stop mindgut
#sudo systemctl start mindgut


#source .venv/bin/activate

#./cloud_sql_proxy -instances=mindgut-dd760:asia-south2:mindgut=tcp:5432 &
# uvicorn app.main:app --reload --host 0.0.0.0 --port 8080
#ngrok http 8080

# https://cd212b948f24.ngrok-free.app 
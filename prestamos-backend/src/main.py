from src.database.database_config import create_tables
from fastapi import FastAPI
from src.lib.products.routes import router as products_routes
from src.lib.users.routes import router as users_routes
from src.lib.prestamos.routes import prestamos_routes
from fastapi.middleware.cors import CORSMiddleware
from src.seed import seed_users

app = FastAPI()

app.include_router(products_routes)
app.include_router(users_routes)
app.include_router(prestamos_routes)



app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    await create_tables()
    await seed_users()


@app.get("/")
def root():
    return {"message": "Hello World"}

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from db.database import engine, Base
import routes.posts as posts
import routes.users as users

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/media", StaticFiles(directory="media"), name="media")

app.include_router(posts.router, tags=["Posts"])
app.include_router(users.router, tags=["Users"])


@app.get("/")
def healthcheck():
    return {"message": "Server is up and running!"}

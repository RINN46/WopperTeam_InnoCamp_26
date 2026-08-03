import fastapi
from starlette.templating import Jinja2Templates

app = fastapi.FastAPI()
templates = Jinja2Templates(directory="Front_end")

@app.get("/")
async def root():
    pass
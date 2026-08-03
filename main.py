import fastapi
from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.templating import Jinja2Templates

users = []

class User:
    def init_user(self, login: str, password: str, ID1: int):
        self.login = login
        self.password = password
        self.id = ID1

app = fastapi.FastAPI()
templates = Jinja2Templates(directory="Front_end")

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse(request, "Regestr_Web.html", {})

def check_login(login):
    if 5<=len(login)<=75:
        for i in login:
            if not (i.isalpha() or i.isdigit() or i in ["-", "_"]):
                return False
        for i in users:
            if i.login == login:
                return False
        return True
    return False

def first_id():
    a = 0
    while a in sorted(users, key=lambda x: x["ID"]):
        a += 1
    return a

@app.post("/reg")
async def reg(login: str, password: str, email: str, name: str, clock: int, tags: str, biography: str,
              notification: int, confirm: bool):
    if not check_login(login):
        return {"OK": False, "id": 0}
    if not check_password(password):
        return {"OK": False, "id": 0}
    return {"OK": True, "id": first_id()}


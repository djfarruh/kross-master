from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
from app.model import db, Contact
import psycopg2
app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")

templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))
@app.get("/register.html", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@app.get("/index.html", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/about.html", response_class=HTMLResponse)
async def about(request: Request):
    return templates.TemplateResponse("about.html", {"request": request})

@app.get("/contact.html", response_class=HTMLResponse)
async def contact(request: Request):
    return templates.TemplateResponse("contact.html", {"request": request})

@app.get("/blog.html", response_class=HTMLResponse)
async def blog(request: Request):
    return templates.TemplateResponse("blog.html", {"request": request})

@app.get("/blog-single.html", response_class=HTMLResponse)
async def blog_single(request: Request):
    return templates.TemplateResponse("blog-single.html", {"request": request})

@app.get("/portfolio.html", response_class=HTMLResponse)
async def portfolio(request: Request):
    return templates.TemplateResponse("portfolio.html", {"request": request})

@app.get("/create-user", response_class=HTMLResponse)
async def portfolio(request: Request):
    return templates.TemplateResponse("create_user.html", {"request": request})

@app.post("/create-user")
async def portfolio(request: Request):
    form = await request.form()
    fullname = form.get("fullname")
    email = form.get("email")
    text = form.get("text")

    user = Contact(fullname=fullname, email=email, text=text)
    db.add(user)
    db.commit()
    db.close()


# 📝 Bloggy — A Django Blog Website

Bloggy is a fully functional blog platform built with Django, featuring user authentication, admin panel access, and a clean UI. It's designed as a resume project to showcase backend development skills using Django and Python.

## 🔗 Live Demo

👉 [Visit Bloggy](https://bloggy-ten.vercel.app/)

---

## 🚀 Features

- ✅ User Registration & Login  
- ✅ Create, Read, Update, Delete (CRUD) blog posts  
- ✅ Django Admin Panel access  
- ✅ Profile pictures for users  
- ✅ Responsive frontend using custom CSS  
- ✅ Static and media file handling  
- ✅ Deployed on Render  

---



## 🛠 Tech Stack

- **Backend**: Django (Python)  
- **Frontend**: HTML, CSS (custom)  
- **Database**: SQLite (default)  
- **Deployment**: Render, Vercel
- **Version Control**: Git & GitHub  

---

## Deploying on Vercel

Vercel detects the Django project from `manage.py` and uses the WSGI application in `blogspot/wsgi.py`.
Add these environment variables in the Vercel project settings:

- `SECRET_KEY` (required; use a unique secret value)
- `DEBUG` = `False`
- `DATABASE_URL` (recommended; use a persistent PostgreSQL database)

For Supabase Storage uploads, set `SUPABASE_S3_ACCESS_KEY`, `SUPABASE_S3_SECRET_KEY`,
and `SUPABASE_S3_ENDPOINT`. `SUPABASE_PROJECT_REF` is inferred from the standard
`<project-ref>.storage.supabase.co` or `<project-ref>.supabase.co` endpoint if omitted. The `blog-images` bucket must exist
and be public because image URLs are served without signed URLs.
Without these storage variables, uploaded files use local disk, which is not persistent on Vercel.

---




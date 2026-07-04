# Simple LMS API

Backend **Learning Management System (LMS)** menggunakan **Django REST Framework** dengan implementasi berbagai teknologi backend modern untuk mendukung autentikasi, manajemen course, background task, caching, logging, serta containerization.

## Tech Features

- PostgreSQL Database
- Redis Cache
- MongoDB Logging
- Celery Worker & Celery Beat
- RabbitMQ Message Broker
- Docker & Docker Compose
- Swagger Documentation (OpenAPI)
- JWT Authentication

---

# Features

### Authentication
- ✅ User Registration
- ✅ JWT Login
- ✅ Current User Profile
- ✅ Update Profile

### Course Management
- ✅ List Course
- ✅ Course Detail
- ✅ Create Course
- ✅ Update Course
- ✅ Delete Course

### Enrollment
- ✅ Enroll Course
- ✅ My Courses
- ✅ Lesson Progress

### Additional Features

- ✅ Redis Cache
- ✅ MongoDB Activity Logging
- ✅ Learning Analytics
- ✅ Celery Background Task
- ✅ Celery Beat Scheduled Task
- ✅ RabbitMQ Broker
- ✅ Flower Monitoring
- ✅ Swagger API Documentation
- ✅ Dockerized Deployment
- ✅ Unit Testing

---

# System Architecture

![Architecture](docs/architecture.png)

---

# Tech Stack

| Technology | Description |
|------------|-------------|
| Django REST Framework | REST API Framework |
| PostgreSQL | Main Database |
| Redis | Cache & Celery Result Backend |
| MongoDB | Activity Logging Database |
| RabbitMQ | Message Broker |
| Celery | Background Task |
| Celery Beat | Scheduled Task |
| Flower | Celery Monitoring |
| Docker | Containerization |
| Swagger (drf-spectacular) | API Documentation |

---

# Project Structure

```
simple-lms/
│
├── config/
├── courses/
├── docs/
├── Dockerfile
├── docker-compose.yml
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

---

# Running Project

Clone repository

```bash
git clone https://github.com/ajimaruu/final-lms.git
cd final-lms
```

Copy environment

```bash
cp .env.example .env
```

Build Docker

```bash
docker-compose up --build
```

Migration

```bash
docker-compose exec web python manage.py migrate
```

Create Superuser

```bash
docker-compose exec web python manage.py createsuperuser
```

Run Server

```
http://localhost:8000
```

---

# Service URL

| Service | URL |
|----------|-----|
| Django API | http://localhost:8000 |
| Swagger UI | http://localhost:8000/api/docs |
| OpenAPI Schema | http://localhost:8000/api/schema |
| Flower | http://localhost:5555 |
| RabbitMQ Management | http://localhost:15672 |

---

# API Documentation

Swagger UI digunakan untuk menguji seluruh endpoint API secara interaktif.

![Swagger](docs/postman-api.png)

---

# Authentication

## Login Endpoint

```
POST /api/auth/login
```

Request Body

```json
{
    "username":"aji",
    "password":"aji123"
}
```

Response

```json
{
    "access_token":"JWT_TOKEN"
}
```

### Login Success

![Login](docs/login-success.png)

---

# Course API

## Get All Courses

```
GET /api/courses
```

Endpoint ini telah mengimplementasikan **Redis Cache** sehingga request berikutnya akan mengambil data dari Redis tanpa mengakses PostgreSQL secara langsung.

### Example Response

```json
[
    {
        "id":1,
        "title":"Belajar Django"
    }
]
```

### API Documentation

![Course API](docs/courses-api.png)

---

# Django Administration

Django Admin digunakan untuk mengelola seluruh data aplikasi seperti:

- User
- Category
- Course
- Enrollment
- Progress

![Admin](docs/django-admin.png)

---

# Docker

Seluruh aplikasi dijalankan menggunakan Docker Compose sehingga seluruh service dapat berjalan secara terisolasi.

Container yang digunakan:

- Django
- PostgreSQL
- Redis
- MongoDB
- RabbitMQ
- Celery Worker
- Celery Beat
- Flower

![Docker](docs/docker.png)
![DockerDesktop](docs/docker-desktop.png)

---

# Redis Cache

Redis digunakan sebagai:

- Django Cache Backend
- Celery Result Backend

Testing Redis

```bash
docker-compose exec redis redis-cli
```

```redis
KEYS *
```

Contoh hasil cache

![Redis](docs/redis.png)

---

# MongoDB Logging

MongoDB digunakan untuk menyimpan:

- Activity Logs
- Learning Analytics

Contoh query

```javascript
db.activity_logs.find().pretty()
```

Output

```javascript
{
    user_id:99,
    action:"TEST_MANUAL",
    detail:"Testing koneksi langsung"
}
```

Screenshot

![MongoDB](docs/mongodb.png)

---

# RabbitMQ

RabbitMQ digunakan sebagai Message Broker untuk komunikasi antara Django dan Celery Worker.

Dashboard RabbitMQ

![RabbitMQ](docs/rabbit.png)

---

# Celery Worker

Background Task yang diimplementasikan:

- Send Enrollment Email
- Generate Certificate
- Export Course Report
- Update Course Statistics

Seluruh task dijalankan secara asynchronous menggunakan Celery dan RabbitMQ.

---

# Flower Monitoring

Flower digunakan untuk melakukan monitoring Celery Worker secara realtime.

## Worker

![Flower Worker](docs/flower.png)

## Task Monitoring

![Flower Tasks](docs/flower2.png)

---

# Testing

Menjalankan seluruh unit test

```bash
docker-compose exec web python manage.py test
```

Hasil pengujian

![Testing](docs/test.png)

---

# Background Tasks

Task yang telah diimplementasikan:

- Send Enrollment Email
- Generate Certificate
- Export Course Report
- Update Course Statistics

Task dijalankan secara asynchronous menggunakan Celery Worker dengan RabbitMQ sebagai broker.

---

# Redis Cache Workflow

```
Client
   │
   ▼
Django REST API
   │
   ▼
Redis Cache
   │
   ├──────── Cache Hit
   │             │
   │             ▼
   │      Return Response
   │
   └──────── Cache Miss
                 │
                 ▼
            PostgreSQL
                 │
                 ▼
          Save to Redis
                 │
                 ▼
          Return Response
```

---

# MongoDB Logging Workflow

```
User Request
      │
      ▼
 Django REST API
      │
      ▼
 MongoDB Logging
      │
      ▼
 Activity Logs
      │
      ▼
 Learning Analytics
```

---

# Documentation

| Screenshot | Description |
|------------|-------------|
| architecture.png | System Architecture |
| docker.png | Docker Containers |
| postman-api.png | Swagger Documentation |
| login-success.png | JWT Login |
| course-api.png | Course API |
| django-admin.png | Django Administration |
| flower.png | Celery Worker |
| flower2.png | Celery Task Monitoring |
| rabbit.png | RabbitMQ Dashboard |
| mongodb.png | MongoDB Activity Logging |
| redis.png | Redis Cache |
| test.png | Unit Testing |

---

# Author

**Aji Bayu Seno**
A11.2023.14885

Backend Final Project – Learning Management System (LMS)

Repository:
https://github.com/ajimaruu/final-lms
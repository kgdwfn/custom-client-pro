import os

bind = "0.0.0.0:8000"
workers = 8
threads = 9
timeout = 30
worker_class = 'gthread'
max_requests = 500
max_requests_jitter = 50
wsgi_app = "app.wsgi.application"

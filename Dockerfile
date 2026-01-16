FROM python:3.12-slim

RUN groupadd -r appgroup && useradd -r -u 1000 -g appgroup -d /opt/app user

WORKDIR /opt/app

COPY --chown=user:appgroup . .

RUN mkdir -p /opt/app/staticfiles
RUN chown -R user:appgroup /opt/app/staticfiles

RUN pip install --no-cache-dir -i https://mirrors.aliyun.com/pypi/simple/ -r requirements.txt

USER user

EXPOSE 8000

CMD ["sh", "-c", "python manage.py collectstatic --noinput && exec gunicorn --config gunicorn.conf.py app.wsgi:application"]















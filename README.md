# fastAPI с SQLAlchemy и пользователями fastapi-users

### Виртуальное окружение
- создать ```python3 -m venv venv```
- активировать ```. venv/bin/activate```
### Установка зависимостей
```pip install -r reqiurements.txt```

### запуск
```uvicorn backend.main:app```   с ключём `--reload` в разработке

### [localhost](http://127.0.0.1:8000/docs#/)

### Миграции alembic
- ```alembic revision --autogenerate -m "комментарий для удобства"```
- ```alembic upgrade head``` 
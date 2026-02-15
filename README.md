# Порядок тестирования
- Будет поднят Docker-образ python3.12-alpine
- На неё установятся:
  * postgresql 16.1
  * python3.12
- Далее из корня репозитория будет вызван скрипт:
```bash
pip3 install -r requirements.txt
python3 main.py --port 8080
```
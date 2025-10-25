Kubernetes Demo — Flask Backend + Nginx Frontend

Простой пример микросервисного приложения для демонстрации работы Kubernetes, включающий:

Backend — REST API на Python (Flask);

Frontend — Nginx, выступающий в роли прокси-сервера;

Деплой и сервисы Kubernetes (Deployment + Service);

Namespace demo.

Backend

Описание:
Flask-приложение, которое возвращает JSON с именем сервиса и хоста.
Слушает порт 8080.

Проверка вручную (локально)
docker build -t backend:1.0 ./backend
docker run -p 8080:8080 backend:1.0


Frontend

Описание
Nginx выступает как reverse proxy — принимает запросы на порт 80
и перенаправляет их на внутренний сервис backend:8080.

Проверка вручную (локально)
docker build -t frontend:1.0 ./frontend
docker run -p 80:80 frontend:1.0


Деплой в Kubernetes (через Minikube)
1) Запуск Minikube
minikube start
minikube status

2) Сборка Docker-образов
docker build -t backend:1.0 .\backend
docker build -t frontend:1.0 .\frontend

3) Загрузка образов в кластер 
minikube image load backend:1.0
minikube image load frontend:1.0

4) Применение манифестов
kubectl apply -f .\k8s\namespace.yaml
kubectl apply -f .\k8s\backend-deployment.yaml
kubectl apply -f .\k8s\backend-service.yaml
kubectl apply -f .\k8s\frontend-deployment.yaml
kubectl apply -f .\k8s\frontend-service.yaml

5) Проверка статуса
kubectl get pods,svc -n demo

6) Получение URL и открытие приложения
minikube service frontend -n demo --url

7) Удаление ресурсов
kubectl delete ns demo




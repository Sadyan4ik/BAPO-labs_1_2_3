Структура:
    /k8s:
        deployment.yaml
        ingress.yaml
        service.yaml
    main.py
    requirements.txt
    Dockerfile
    docker-compose.yml
    .env

(в корне)
Сборка:
    minikube start --driver=docker
    minikube docker-env

    eval $(minikube docker-env)

    docker build -t ip-app:latest .

(в k8s)
Запуск:
    kubectl apply -f deployment.yaml
    kubectl apply -f service.yaml
    minikube addons enable ingress
    kubectl apply -f ingress.yaml

    kubectl port-forward service/ip-app-service 8888:80

    http://localhost:8888
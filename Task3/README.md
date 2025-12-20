Структура:
    /k8s:
        deployment.yaml
        ingress.yaml
        service.yaml

    /grafana:

        /provisioning:
            # Настройка источника данных и дашборда
            /dashboards:
                dashboards.yml
                fastapi-dashboard.json.json

            /datasources:
                datasources.yml

    /services:
        ip_provider.py
        ipapi.py
        jsonip.py
        state.py

    prometheus.yml
    Dockerfile
    docker-compose.yml
    main.py
    requirements.txt

(в корне)
Сборка:
    minikube start --driver=docker
    minikube docker-env

    eval $(minikube docker-env)

    docker build -t ip-app:latest .

(в k8s)
Запуск:
    chmod +x deploy.sh
    ./deploy.sh

    открыть http://localhost:8888
    открыть http://localhost:3000
    открыть http://localhost:9090

Удаление подов:
    kubectl delete pods --all
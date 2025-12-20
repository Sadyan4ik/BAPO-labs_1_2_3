Структура:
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

запуск контейнера docker-compose:
    1 docker-compose up --build
    2 открыть http://localhost:8000

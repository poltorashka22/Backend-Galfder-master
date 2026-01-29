# Galfder 🦆

#### Используемый стек:

🐍 Python3.12
🐍 Django  
🐍 Django Ninja
🐍 Pytest
🏷️ Postgres
🏷 S3 Storage

----------------------  

# 📗 1. Установка

## Убедитесь, что direnv установлен. Если нет, установите его:

```bash
brew install direnv # Для macOS
sudo apt install direnv # Для Ubuntu/Debian
```

## При первом запуске необходимо настроить переменные окружения:

```bash
direnv allow .
```


Для интеграции direnv с оболочкой bash необходимо добавить соответствующий хук. Подробная инструкция доступна ниже

[Хуки для direnv](https://direnv.net/docs/hook.html)

## Скопируйте файл примера конфигурации в рабочий конфиг и актуализируйте его данными:

```bash
cp infra/example.config.toml infra/config.toml
```

## Также при первом запуске необходимо инициализировать auth_client. (если собираетесь использовать админку keycloak)

```bash
make openapi
```

Скрипт автоматически скачает и установит библиотеку для работы с auth_client.

# 📗 2. Запуск проекта

## 2.1. Запуск проекта при помощи докера

```bash
make compose
```

## 2.2. Инициализация виртуального окружения UV

- Активируем окружение;

```bash
uv venv
```

- Устанавливаем зависимости;

```bash
uv sync
make openapi
```

- Ставим pre-commit для линта кода; **обязательно**

```bash
pre-commit install
```

# 📗 3. Использование

## 3.1 Линтеры

Запуск линтеров по всему проекту:

```bash
make lint
```

## 3.2 Миграции

- Генерация новой миграции

```bash
make makemigrations MSG="migration_name"
```

- Применение миграций

```bash
make migrate
```

## 3.3 Собираем статику

```bash
make collectstatic
```

## 3.4 Создаем суперпользователя

```bash
make createsuperuser
```


# 📗 4. Команды Makefile можно посмотреть в файле Makefile

# 📗 5. Подготовка к локальной разработке

## Для корректной работы необходимо убедиться, что в файле /etc/hosts присутствуют следующие записи:

```plaintext
127.0.0.1   backend.local
127.0.0.1   docs.local
```

## Шаги проверки:

```bash
sudo cat /etc/hosts
```

### Если данных записей нет, добавьте их туда и сбросьте кеш DNS:

#### macOS

```bash
sudo dscacheutil -flushcache
sudo killall -HUP mDNSResponder
```

#### Linux

```bash
sudo systemctl restart network-manager
```

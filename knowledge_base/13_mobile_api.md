# Mobile API

## Обзор

Упрощённый API для мобильных приложений (iOS, Android).

## Аутентификация

### POST /mobile/v1/auth/login

Request:
```json
{
  "email": "user@quantumforge.io",
  "password": "secure_password",
  "device_id": "iphone_12345"
}
```

Response:
```json
{
  "access_token": "eyJhbGc...",
  "refresh_token": "eyJhbGc...",
  "user": {
    "id": "usr_123",
    "name": "Eira Korhonen",
    "role": "engineer"
  }
}
```

## Мои цифровые двойники

### GET /mobile/v1/twins

Response:
```json
{
  "twins": [
    {
      "id": "dt_123",
      "name": "Turbine A1",
      "type": "wind_turbine",
      "status": "active",
      "health_score": 0.95,
      "last_update": "2024-02-04T10:00:00Z"
    }
  ]
}
```

## Метрики в реальном времени

### GET /mobile/v1/twins/{id}/metrics/live

Response:
```json
{
  "metrics": [
    {"name": "power_output", "value": 4.5, "unit": "MW"},
    {"name": "rpm", "value": 18.5, "unit": "rpm"},
    {"name": "temperature", "value": 65, "unit": "°C"}
  ],
  "timestamp": "2024-02-04T10:30:00Z"
}
```

## Push notifications

### Регистрация device token

POST /mobile/v1/push/register

Request:
```json
{
  "device_id": "iphone_12345",
  "token": "apns_token_xyz",
  "platform": "ios"
}
```

### Типы уведомлений
- Критические алерты
- Завершение симуляции
- Системные обновления

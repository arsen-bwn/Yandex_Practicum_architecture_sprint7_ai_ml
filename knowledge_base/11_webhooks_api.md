# Webhooks API

## Обзор

Digital Twin Platform поддерживает webhooks для уведомлений о событиях в реальном времени.

## Настройка webhook

### POST /api/v1/webhooks

Request:
```json
{
  "url": "https://your-server.com/webhook",
  "events": ["twin.created", "simulation.completed"],
  "secret": "your_secret_key"
}
```

Response:
```json
{
  "id": "wh_12345",
  "url": "https://your-server.com/webhook",
  "events": ["twin.created", "simulation.completed"],
  "created_at": "2024-02-04T10:00:00Z"
}
```

## События

### twin.created
Новый цифровой двойник создан

### twin.updated
Цифровой двойник обновлён

### twin.deleted
Цифровой двойник удалён

### simulation.started
Симуляция запущена

### simulation.completed
Симуляция завершена

### simulation.failed
Симуляция завершилась с ошибкой

### alert.triggered
Сработал алерт по метрикам

## Формат payload

```json
{
  "event": "simulation.completed",
  "timestamp": "2024-02-04T10:30:00Z",
  "data": {
    "simulation_id": "sim_67890",
    "twin_id": "dt_12345",
    "status": "success",
    "results": {...}
  }
}
```

## Безопасность

Каждый webhook подписывается с помощью HMAC-SHA256:
- Header: X-Signature
- Используйте secret для проверки подписи

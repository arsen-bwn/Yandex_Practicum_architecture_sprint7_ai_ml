# Справочник кодов ошибок

## HTTP статус коды

### 2xx Success
- 200 OK: успешный запрос
- 201 Created: ресурс создан
- 204 No Content: успешно, нет тела ответа

### 4xx Client Errors
- 400 Bad Request: невалидный запрос
- 401 Unauthorized: не аутентифицирован
- 403 Forbidden: нет прав доступа
- 404 Not Found: ресурс не найден
- 429 Too Many Requests: превышен rate limit

### 5xx Server Errors
- 500 Internal Server Error: ошибка сервера
- 502 Bad Gateway: проблема с upstream сервисом
- 503 Service Unavailable: сервис временно недоступен

## Коды ошибок приложения

### AUTH_001
Недействительный email или пароль

### AUTH_002
Токен истёк

### AUTH_003
Недостаточно прав

### TWIN_001
Цифровой двойник не найден

### TWIN_002
Недопустимая конфигурация twin

### TWIN_003
Превышено максимальное количество twins для тарифа

### SIM_001
Симуляция уже запущена

### SIM_002
Недостаточно ресурсов для симуляции

### SIM_003
Ошибка выполнения симуляции

### API_001
Недопустимый формат запроса

### API_002
Отсутствует обязательный параметр

## Формат ошибки

```json
{
  "error": {
    "code": "TWIN_001",
    "message": "Digital twin not found",
    "details": "Twin with ID dt_12345 does not exist",
    "request_id": "req_abc123"
  }
}
```

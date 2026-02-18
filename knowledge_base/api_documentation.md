# API Документация Digital Twin Platform

## Базовые эндпоинты

### Authentication API

**Базовый URL:** `https://api.quantumforge.io/v1`

#### POST /auth/login
Аутентификация пользователя в системе.

**Request:**
```json
{
  "email": "user@example.com",
  "password": "secure_password"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1...",
  "refresh_token": "eyJhbGciOiJIUzI1...",
  "expires_in": 3600
}
```

### Digital Twin API

#### GET /twins
Получение списка всех цифровых двойников пользователя.

**Headers:**
- Authorization: Bearer {access_token}

**Response:**
```json
{
  "twins": [
    {
      "id": "dt-12345",
      "name": "Turbine Model A",
      "type": "industrial_turbine",
      "status": "active",
      "created_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

#### POST /twins
Создание нового цифрового двойника.

**Request:**
```json
{
  "name": "Новая модель",
  "type": "industrial_turbine",
  "parameters": {
    "max_rpm": 3600,
    "power_output": 5000
  }
}
```

#### GET /twins/{twin_id}/metrics
Получение метрик цифрового двойника.

**Response:**
```json
{
  "twin_id": "dt-12345",
  "metrics": {
    "temperature": 85.5,
    "pressure": 1.2,
    "vibration": 0.05,
    "efficiency": 94.2
  },
  "timestamp": "2024-02-04T14:30:00Z"
}
```

## Rate Limits

- Стандартный план: 1000 запросов в час
- Professional план: 10000 запросов в час
- Enterprise план: без ограничений

## Коды ошибок

- 400: Неверный запрос
- 401: Не авторизован
- 403: Доступ запрещён
- 404: Ресурс не найден
- 429: Превышен лимит запросов
- 500: Внутренняя ошибка сервера

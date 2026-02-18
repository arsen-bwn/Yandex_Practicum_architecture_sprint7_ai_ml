# Схема базы данных

## RelationStore (транзакционная БД)

### Таблица users
- id (UUID, PK)
- email (VARCHAR, UNIQUE)
- password_hash (VARCHAR)
- role (ENUM: admin, engineer, viewer)
- created_at (TIMESTAMP)

### Таблица digital_twins
- id (UUID, PK)
- name (VARCHAR)
- type (VARCHAR)
- owner_id (UUID, FK -> users.id)
- status (ENUM: active, inactive, archived)
- config (JSONB)
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)

### Таблица simulations
- id (UUID, PK)
- twin_id (UUID, FK -> digital_twins.id)
- started_at (TIMESTAMP)
- finished_at (TIMESTAMP)
- status (ENUM: running, completed, failed)
- parameters (JSONB)
- results (JSONB)

### Таблица metrics
- id (BIGSERIAL, PK)
- twin_id (UUID, FK -> digital_twins.id)
- metric_name (VARCHAR)
- value (FLOAT)
- timestamp (TIMESTAMP)
- unit (VARCHAR)

## DocuVault (документная БД)

### Collection: twin_configs
Хранение полных конфигураций цифровых двойников

### Collection: audit_logs
Логи всех действий пользователей

### Collection: reports
Сгенерированные отчёты и аналитика

## CacheFlux (кэш)

- Сессии пользователей (TTL: 1 час)
- Конфигурации (TTL: 5 минут)
- Результаты симуляций (TTL: 30 минут)

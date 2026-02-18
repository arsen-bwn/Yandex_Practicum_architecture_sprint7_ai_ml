# Практики безопасности

## Аутентификация и авторизация

### OAuth 2.0
Используется для внешних интеграций

### JWT токены
- Access token: 1 час
- Refresh token: 30 дней
- Подпись: RS256

### Role-Based Access Control (RBAC)
Роли:
- Admin: полный доступ
- Engineer: создание и управление twins
- Viewer: только просмотр

## Безопасность данных

### Encryption at rest
- Все данные в RelationStore зашифрованы (AES-256)
- Ключи хранятся в CloudNexus Key Management

### Encryption in transit
- TLS 1.3 для всех соединений
- Certificate pinning для мобильных приложений

### Backup
- Ежедневные бэкапы
- Retention: 30 дней
- Offsite storage

## Сетевая безопасность

### Firewall
- Ограничение доступа по IP
- VPN для удалённых сотрудников

### DDoS protection
- CloudNexus Shield
- Rate limiting на API Gateway

## Compliance

### SOC 2 Type II
Ежегодный аудит

### GDPR
- Right to be forgotten
- Data portability
- Consent management

### ISO 27001
Процессы информационной безопасности

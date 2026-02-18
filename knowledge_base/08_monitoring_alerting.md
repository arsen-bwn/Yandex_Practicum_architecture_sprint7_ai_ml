# Мониторинг и алертинг

## Система мониторинга

### MetricWatch
Сбор метрик с приложений и инфраструктуры:
- CPU, Memory, Disk usage
- Request rate, latency
- Error rate
- Custom business metrics

### VisualMetrics
Визуализация метрик:
- Дашборды по микросервисам
- Инфраструктурные метрики
- Бизнес-метрики

## Алерты

### Critical (P1)
- Service down
- Database connection lost
- Error rate > 5%
- Response time > 5 секунд

Уведомления: PagerDuty + TeamChat + SMS

### Warning (P2)
- CPU > 80%
- Memory > 85%
- Disk > 90%
- Error rate > 1%

Уведомления: TeamChat

### Info (P3)
- Deployment completed
- Scaling event
- Certificate renewal

Уведомления: Email

## Логирование

### Уровни логов
- ERROR: ошибки приложения
- WARNING: предупреждения
- INFO: информация о работе
- DEBUG: отладочная информация

### Централизованное логирование
- SearchCore для хранения и поиска
- Retention: 30 дней для INFO, 90 дней для ERROR

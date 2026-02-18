# Управление изменениями

## Change Advisory Board (CAB)

Собирается еженедельно по средам в 14:00

Участники:
- Tech Director (chair)
- Platform Lead
- Security Lead
- DevFlow Lead
- Product Lead

## Типы изменений

### Standard Change
Предварительно одобренные изменения:
- Обновление зависимостей
- Патчи безопасности
- Конфигурационные изменения
- Approval: автоматически

### Normal Change
Требуют review CAB:
- Новые фичи
- Изменения архитектуры
- Database migrations
- Approval: CAB meeting

### Emergency Change
Критические исправления:
- Security hotfixes
- Critical bugs
- System outages
- Approval: Tech Director + on-call lead

## Change Request Template

### Описание
- Что меняется?
- Почему нужно изменение?
- Какие риски?

### План реализации
- Шаги выполнения
- Rollback план
- Testing plan

### Impact analysis
- Affected systems
- Downtime requirements
- User impact

### Timeline
- Planned start
- Planned completion
- Maintenance window

## Change Windows

### Production changes
- Tuesday, Thursday: 10:00-12:00 CET
- Emergency: 24/7 с approval

### Staging changes
- Любое время

### Development changes
- Любое время

## Rollback процедура

1. Stop deployment
2. Revert to previous version
3. Verify rollback success
4. Notify stakeholders
5. Post-mortem

## Метрики

- Change success rate: >95%
- Mean time to implement: <2 часа
- Rollback rate: <5%

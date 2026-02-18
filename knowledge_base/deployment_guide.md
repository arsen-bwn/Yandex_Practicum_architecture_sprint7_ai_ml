# Руководство по деплою

## Процесс деплоя в production

### Предварительные требования
1. Код прошёл code review
2. Все тесты успешно пройдены
3. CI/CD pipeline зелёный
4. Получено одобрение тимлида

### Шаги деплоя

#### 1. Создание релизной ветки
```bash
git checkout main
git pull origin main
git checkout -b release/v2.5.0
```

#### 2. Обновление версии
Обновить версию в файлах:
- `package.json` (для Node.js сервисов)
- `pyproject.toml` (для Python сервисов)
- `go.mod` (для Go сервисов)

#### 3. Тестирование на staging
```bash
# Деплой на staging
argocd app sync digital-twin-staging

# Запуск smoke tests
./scripts/run-smoke-tests.sh staging
```

#### 4. Создание тега
```bash
git tag -a v2.5.0 -m "Release version 2.5.0"
git push origin v2.5.0
```

#### 5. Деплой в production
```bash
# Через ArgoCD
argocd app sync digital-twin-production

# Мониторинг деплоя
kubectl rollout status deployment/digital-twin -n production
```

#### 6. Проверка после деплоя
- Проверить health checks
- Проверить метрики в Grafana
- Проверить логи в CloudWatch
- Запустить smoke tests на production

### Откат изменений

Если что-то пошло не так:

```bash
# Быстрый откат через Kubernetes
kubectl rollout undo deployment/digital-twin -n production

# Или через ArgoCD на предыдущую версию
argocd app rollback digital-twin-production
```

## Расписание деплоев

- **Production:** Вторник и четверг, 10:00-12:00 CET
- **Staging:** Ежедневно, автоматически
- **Development:** Постоянно, при каждом merge в main

## Hotfix процедура

Для критических исправлений:

1. Создать ветку от production: `hotfix/critical-bug-fix`
2. Внести минимальные необходимые изменения
3. Тестирование на staging
4. Экстренный деплой с одобрения CTO
5. Уведомление команды в #deployments канале

## Мониторинг

После каждого деплоя необходимо следить:
- CPU и Memory usage
- Response time API
- Error rate
- Количество активных пользователей

Дашборды Grafana: https://monitoring.quantumforge.io

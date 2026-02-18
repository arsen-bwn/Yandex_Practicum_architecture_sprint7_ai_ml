# Процесс разработки

## Git workflow

### Ветки
- main: production код
- develop: integration ветка
- feature/*: новые фичи
- hotfix/*: срочные исправления
- release/*: подготовка релиза

### Процесс
1. Создать ветку от develop
2. Разработка + тесты
3. Pull Request в develop
4. Code review (минимум 2 апрува)
5. Merge после прохождения CI

## AutoDeploy Pipeline

### FlowRunner (на CodeHub)

#### Stage 1: Build
- Линтеры (flake8, eslint)
- Unit тесты
- Сборка ContainerForge образов

#### Stage 2: Test
- Integration тесты
- E2E тесты
- Security scan (Snyk)

#### Stage 3: Deploy Staging
- Автоматический деплой в staging
- Smoke тесты

#### Stage 4: Deploy Production
- Manual approval required
- Blue-green deployment
- Automated rollback при ошибках

## Code Review Guidelines

### Что проверять
- Соответствие требованиям
- Качество кода
- Тесты
- Документация
- Security issues

### Чеклист
- [ ] Код читаем и понятен
- [ ] Тесты покрывают новую функциональность
- [ ] Нет hardcoded credentials
- [ ] Обработаны edge cases
- [ ] Обновлена документация

## Testing

### Unit тесты
Coverage требование: 80%

### Integration тесты
Проверка взаимодействия сервисов

### E2E тесты
Критические пользовательские сценарии

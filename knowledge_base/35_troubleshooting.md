# Руководство по устранению проблем

## Проблемы входа

### Не могу войти в систему

**Симптомы:**
- "Invalid email or password"
- Страница логина не реагирует

**Решение:**
1. Проверьте правильность email и password
2. Убедитесь, что Caps Lock выключен
3. Попробуйте сбросить пароль
4. Проверьте, что аккаунт не заблокирован (5+ failed attempts)
5. Очистите cookies браузера

### Токен истёк

**Симптомы:**
- "Token expired" error
- Автоматический logout

**Решение:**
1. Перелогиньтесь
2. Если проблема повторяется - очистите cookies
3. Проверьте системное время на компьютере

## Проблемы с API

### Rate limit exceeded

**Симптомы:**
- HTTP 429 error
- "Rate limit exceeded" в ответе

**Решение:**
1. Проверьте header X-RateLimit-Reset для времени сброса
2. Реализуйте exponential backoff
3. Кэшируйте responses
4. Рассмотрите upgrade тарифного плана

### API возвращает 500 error

**Симптомы:**
- HTTP 500 Internal Server Error
- Нестабильная работа API

**Решение:**
1. Проверьте status.quantumforge.io для incident
2. Retry с exponential backoff
3. Если проблема персистит - обратитесь в support
4. Укажите request_id из response для быстрой диагностики

## Проблемы с Digital Twins

### Twin не создаётся

**Симптомы:**
- Ошибка при сохранении
- Validation errors

**Решение:**
1. Проверьте все required поля
2. Убедитесь, что не превышен лимит twins для тарифа
3. Проверьте формат данных (JSON schema)
4. Посмотрите детальное сообщение ошибки

### Метрики не обновляются

**Симптомы:**
- Старые данные в dashboard
- "Last updated" показывает старое время

**Решение:**
1. Проверьте подключение к SCADA системе
2. Verify webhook настройки
3. Проверьте API rate limits
4. Посмотрите logs в Admin Panel

### Симуляция не запускается

**Симптомы:**
- Status "pending" долгое время
- Simulation failed без деталей

**Решение:**
1. Проверьте, что нет других running симуляций (лимит)
2. Verify параметры симуляции
3. Проверьте system status
4. Обратитесь в support с simulation_id

## Проблемы производительности

### Медленная загрузка Dashboard

**Симптомы:**
- >5 секунд загрузки
- Browser freezes

**Решение:**
1. Очистите browser cache
2. Используйте современный browser (Chrome, Firefox, Safari)
3. Проверьте internet соединение
4. Reduce количество twins в dashboard
5. Используйте filters для сужения данных

### Timeout при экспорте данных

**Симптомы:**
- Request timeout
- Partial data export

**Решение:**
1. Сузьте date range
2. Export меньшими batch'ами
3. Используйте API вместо UI для больших exports
4. Рассмотрите scheduled exports

## Проблемы интеграции

### SCADA данные не синхронизируются

**Симптомы:**
- Нет новых данных
- Connection errors в logs

**Решение:**
1. Проверьте network connectivity
2. Verify credentials
3. Проверьте firewall rules
4. Validate OPC UA/Modbus configuration
5. Тест подключения через SCADA test tool

### Webhook не срабатывает

**Симптомы:**
- События не приходят
- Webhook показывает errors

**Решение:**
1. Проверьте webhook URL доступен
2. Verify signature validation
3. Проверьте что endpoint отвечает 200
4. Посмотрите webhook logs в Admin Panel
5. Тест webhook через Test button

## Проблемы безопасности

### Аккаунт заблокирован

**Симптомы:**
- "Account locked" message
- Невозможно войти

**Решение:**
1. Подождите 30 минут (auto-unlock)
2. Или обратитесь в support для manual unlock
3. Проверьте email для security alerts

### MFA не работает

**Симптомы:**
- Invalid MFA code
- QR code не сканируется

**Решение:**
1. Проверьте время на телефоне (должно быть синхронизировано)
2. Используйте backup codes
3. Сбросьте MFA в Settings (требуется email verification)
4. Обратитесь в support если нет доступа к email

## Когда обращаться в Support

### Критические проблемы (немедленно)
- Platform недоступна
- Data loss
- Security breach
- Critical functionality broken

### Обычные проблемы (в течение дня)
- Feature не работает
- Вопросы по конфигурации
- Integration issues
- Performance problems

### Информация для Support
При обращении предоставьте:
- User ID / Organization ID
- Request ID (если API error)
- Twin ID / Simulation ID (если applicable)
- Скриншоты с error messages
- Browser console logs (для UI issues)
- Шаги для воспроизведения

### Контакты Support
- Email: support@quantumforge.io
- Portal: support.quantumforge.io
- TeamChat: #support (Enterprise)
- Phone: +358-XX-XXX-XXXX (Enterprise, 24/7)

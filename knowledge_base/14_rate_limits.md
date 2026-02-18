# Rate Limits и квоты

## Лимиты по тарифным планам

### Free Tier
- 100 запросов/час
- 1,000 запросов/день
- Максимум 5 цифровых двойников
- Retention данных: 7 дней

### Professional
- 10,000 запросов/час
- 100,000 запросов/день
- Максимум 100 цифровых двойников
- Retention данных: 90 дней

### Enterprise
- Unlimited запросы
- Unlimited цифровые двойники
- Custom retention
- Dedicated infrastructure

## Headers

### Request
- X-RateLimit-Limit: максимум запросов
- X-RateLimit-Remaining: осталось запросов
- X-RateLimit-Reset: время сброса счётчика (Unix timestamp)

### Response при превышении

HTTP 429 Too Many Requests

```json
{
  "error": "rate_limit_exceeded",
  "message": "You have exceeded your rate limit",
  "retry_after": 3600
}
```

## Burst limits

Кратковременные всплески допускаются:
- Free: до 200 запросов/минуту (burst)
- Professional: до 1,000 запросов/минуту
- Enterprise: no limits

## Рекомендации

1. Кэшируйте ответы на клиенте
2. Используйте batch endpoints где возможно
3. Реализуйте exponential backoff при 429
4. Подпишитесь на webhooks вместо polling

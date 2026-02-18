# Часто задаваемые вопросы (FAQ)

## Общие вопросы

### Что такое Digital Twin Platform?
Digital Twin Platform - это SaaS решение для создания цифровых двойников промышленных объектов. Платформа позволяет моделировать, мониторить и оптимизировать работу физического оборудования в виртуальной среде.

### Кто использует платформу?
Основные пользователи:
- Инженеры: создают и настраивают модели
- Операторы: мониторят состояние оборудования
- Менеджеры: анализируют данные и принимают решения

### В каких индустриях применяется?
- Энергетика (ветряные турбины, гидростанции)
- Производство (заводы, конвейеры)
- Транспорт (логистика, флот)
- Инфраструктура (здания, города)

## Технические вопросы

### Какие данные нужны для создания digital twin?
- CAD модели оборудования (опционально)
- Технические характеристики
- Данные с датчиков (для мониторинга)
- Исторические данные (для ML моделей)

### Как часто обновляются данные?
- Real-time метрики: каждые 1-5 секунд
- Агрегированные данные: каждые 5-15 минут
- Отчёты: ежедневно/еженедельно

### Какие интеграции поддерживаются?
- SCADA системы (OPC UA, Modbus)
- ERP (SAP, Microsoft Dynamics)
- BI (Power BI, Tableau)
- IoT платформы
- Custom WebInterfaces

### Можно ли использовать платформу offline?
Нет, платформа работает в облаке и требует интернет-соединения. Однако edge устройства могут кэшировать данные и синхронизировать при восстановлении связи.

## Аккаунт и доступ

### Как создать аккаунт?
1. Зарегистрироваться на quantumforge.io
2. Подтвердить email
3. Выбрать тарифный план
4. Настроить команду и права доступа

### Как сбросить пароль?
1. Нажать "Forgot password" на странице логина
2. Ввести email
3. Перейти по ссылке в письме
4. Установить новый пароль

### Можно ли использовать SSO?
Да, Enterprise план поддерживает:
- SAML 2.0
- OAuth 2.0
- LDAP/Active Directory

### Как управлять правами доступа?
Используется Role-Based Access Control (RBAC):
- Admin: полный доступ
- Engineer: создание и управление twins
- Viewer: только просмотр

Настройка в Settings -> Users & Permissions

## Биллинг и тарифы

### Какие тарифные планы доступны?
- **Free**: 5 twins, basic features
- **Professional**: 100 twins, advanced features
- **Enterprise**: unlimited, custom features

### Как изменить тарифный план?
Settings -> Billing -> Change Plan
Изменения вступают в силу немедленно, оплата пропорциональна.

### Какие методы оплаты принимаются?
- Credit card (Visa, Mastercard)
- Bank transfer (для Enterprise)
- Purchase order (для Enterprise)

### Можно ли получить возврат?
30-дневная гарантия возврата средств для новых подписок.

## Безопасность

### Где хранятся данные?
Данные хранятся в CloudNexus:
- Primary region: Nordvale (EU)
- Backup region: Baltmore (EU)
- Соответствие GDPR

### Как защищены данные?
- Encryption at rest (AES-256)
- Encryption in transit (TLS 1.3)
- Regular security audits
- SOC 2 Type II certified

### Кто имеет доступ к моим данным?
Только вы и ваша команда. QuantumForge сотрудники не имеют доступа к клиентским данным без явного разрешения (для support cases).

## Производительность

### Какие лимиты на API?
- Free: 100 requests/hour
- Professional: 10,000 requests/hour
- Enterprise: unlimited

### Сколько времени занимает симуляция?
Зависит от сложности модели:
- Простые модели: 10-30 секунд
- Средние модели: 1-5 минут
- Сложные модели: 5-30 минут

### Можно ли запускать параллельные симуляции?
Да:
- Professional: до 5 параллельных симуляций
- Enterprise: unlimited

## Поддержка

### Как связаться с поддержкой?
- Email: support@quantumforge.io
- TeamChat: Enterprise клиенты
- Phone: Enterprise клиенты (24/7)
- Support Portal: support.quantumforge.io

### Какое время ответа поддержки?
- Free: 2 рабочих дня
- Professional: 4 часа (business hours)
- Enterprise: 1 час (24/7)

### Есть ли документация?
Да:
- User Guide: docs.quantumforge.io
- API Documentation: api.quantumforge.io/docs
- Video Tutorials: youtube.com/quantumforge
- Community Forum: community.quantumforge.io

## Разработка и API

### Есть ли sandbox для тестирования?
Да, каждый аккаунт имеет:
- Development environment
- Staging environment
- Production environment

### Где найти API документацию?
api.quantumforge.io/docs
Интерактивная документация с примерами кода.

### Какие SDK доступны?
- SnakeScript SDK
- WebScript/TypedWeb SDK
- FastLang SDK
- CLI tool

### Можно ли экспортировать данные?
Да, через:
- API endpoints
- CSV/JSON export в UI
- Database replication (Enterprise)

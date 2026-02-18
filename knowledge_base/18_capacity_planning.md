# Планирование мощностей

## Текущая инфраструктура

### OrchestraPod Cluster
- 12 nodes (8 CPU, 32 GB RAM каждая)
- 50% average utilization
- Auto-scaling: 8-20 nodes

### RelationStore
- Primary: 16 CPU, 64 GB RAM, 2 TB SSD
- Replicas: 2x (read replicas)
- Current usage: 800 GB (40%)

### CacheFlux
- Cluster: 3 nodes (4 CPU, 16 GB RAM)
- Memory usage: 60%

### StreamPipe
- 6 brokers
- 500 GB storage per broker
- Current throughput: 50,000 msg/sec

## Прогнозы роста

### Пользователи
- Текущие: 150 активных пользователей
- Рост: +30% в год
- Прогноз 2025: 200 пользователей
- Прогноз 2026: 260 пользователей

### Цифровые двойники
- Текущие: 500 twins
- Рост: +50% в год
- Прогноз 2025: 750 twins
- Прогноз 2026: 1,125 twins

### Запросы
- Текущие: 1M requests/day
- Рост: +40% в год
- Прогноз 2025: 1.4M req/day
- Прогноз 2026: 2M req/day

## План масштабирования

### Q1 2025
- Добавить 2 OrchestraPod nodes
- Увеличить RelationStore до 3 TB
- Upgrade CacheFlux nodes до 32 GB RAM

### Q3 2025
- Внедрить multi-region deployment
- Добавить 4 StreamPipe brokers
- Database sharding preparation

### Q1 2026
- Database sharding implementation
- Additional region: Skandport
- 24 OrchestraPod nodes

## Бюджет

### 2024
- Infrastructure: 60,000 EUR/year
- Licenses: 20,000 EUR/year
- Support: 15,000 EUR/year
- Total: 95,000 EUR/year

### 2025 (прогноз)
- Infrastructure: 90,000 EUR/year (+50%)
- Licenses: 25,000 EUR/year
- Support: 20,000 EUR/year
- Total: 135,000 EUR/year

## Monitoring

Еженедельный review метрик:
- Resource utilization
- Response times
- Error rates
- User growth
- Storage usage

Quarterly capacity review с management

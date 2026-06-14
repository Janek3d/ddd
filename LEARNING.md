# DDD Learning Exercises

Work through these exercises in order. Each one builds on the previous. **Do not peek at AI solutions** — use the hints and existing code as references.

---

## Exercise A — Add a `Duration` value object

**Goal:** Compute flow duration from `start_time` and `end_time` without duplicating logic in use cases or repositories.

**Files to touch:**
- `netflow/domain/value_objects/duration.py` (create)
- `netflow/domain/entities/flow_record.py`
- `netflow/tests/domain/test_value_objects_and_flow_record.py`

**Hints:**
- A value object is immutable (`@dataclass(frozen=True)`).
- Add a property or method on `FlowRecord` that returns `Duration`, not a raw `timedelta`.
- `Duration` could expose `total_seconds: int` or `as_timedelta()`.

**Acceptance criteria:**
- [ ] `Duration` rejects negative durations
- [ ] `FlowRecord.duration` returns correct seconds for a sample flow
- [ ] Unit test covers at least one valid and one invalid case

---

## Exercise B — Implement `GetTopTalkers` (required)

**Goal:** Group flows by source IP, sum bytes, return top N talkers sorted by total bytes descending.

**Files to touch:**
- `netflow/application/use_cases/get_top_talkers.py`
- `netflow/tests/application/test_get_top_talkers.py` (remove `@pytest.mark.skip`)

**Hints:**
- Fetch flows via `self._repo.list_all(limit=...)` — for learning, a large limit is fine.
- Aggregation belongs in the **application layer** for this exercise (domain service is also valid if you prefer).
- Return `TopTalkerDto` instances, not raw dicts.
- Do **not** import CSV or Elasticsearch modules here.

**Acceptance criteria:**
- [ ] `GetTopTalkers(repo).execute(limit=5)` returns at most 5 results
- [ ] Results are sorted by `total_bytes` descending
- [ ] `flow_count` reflects the number of flows per source IP
- [ ] `test_get_top_talkers.py` passes without skip
- [ ] `GET /api/flows/top-talkers/` returns 200 with results

---

## Exercise C — Add a third repository (Django ORM)

**Goal:** Prove the repository interface is truly swappable by adding PostgreSQL/SQLite persistence.

**Files to touch:**
- `netflow/infrastructure/persistence/models.py` (Django ORM model — infrastructure only)
- `netflow/infrastructure/repositories/django_orm_flow_repository.py`
- `netflow/infrastructure/repositories/factory.py`
- `config/settings.py` (add `django` backend option)

**Hints:**
- The ORM model is **not** your domain entity. Map ORM rows → `FlowRecord` in the repository.
- Add a management command `load_sample_csv_to_db` to seed from CSV.
- Register `"django"` as a third `FLOW_REPOSITORY_BACKEND` value.

**Acceptance criteria:**
- [ ] `FLOW_REPOSITORY_BACKEND=django python manage.py query_flows` works
- [ ] Use cases unchanged
- [ ] Integration test for `DjangoOrmFlowRepository`

---

## Exercise D — New use case: `FindFlowsBetweenSubnets`

**Goal:** Add business capability without touching infrastructure.

**Files to touch:**
- `netflow/application/use_cases/find_flows_between_subnets.py` (create)
- `netflow/interfaces/api/views.py` (optional endpoint)
- `netflow/tests/application/test_find_flows_between_subnets.py`

**Hints:**
- Accept CIDR strings in the use case input (or a small input DTO), convert to `ipaddress.ip_network`.
- Reuse `SearchFlows` or call the repository directly — both are valid; note the trade-off.
- Filtering by subnet is easier in Python after fetch (CSV) or via ES `ip_range` query (stretch).

**Acceptance criteria:**
- [ ] Use case returns flows where src IP is in `subnet_a` and dst IP is in `subnet_b`
- [ ] No changes to `CsvFlowRepository` or `ElasticsearchFlowRepository` required for basic version
- [ ] Unit test with `FakeFlowRepository`

---

## Exercise E — CQRS-lite: CSV writes, Elasticsearch reads (stretch)

**Goal:** Separate write and read models while keeping a unified query interface.

**Hints:**
- Define `FlowWriteRepository` with `save(flow)` — CSV implementation appends rows.
- Keep `FlowRepository` for reads — ES implementation only.
- A small application service coordinates write-then-index (sync is fine for learning).

**Acceptance criteria:**
- [ ] Writing a flow to CSV also appears in ES after index refresh
- [ ] Read use cases still depend only on `FlowRepository`
- [ ] Clear comment documenting the read/write split

---

## How to verify your progress

```bash
# Domain + application tests (no ES needed)
pytest netflow/tests/domain netflow/tests/application -v

# CSV integration
pytest netflow/tests/infrastructure/test_csv_flow_repository.py -v

# API tests
pytest netflow/tests/interfaces/test_api.py -v

# Manual backend swap
python manage.py query_flows --src-ip 10.0.0.1
docker compose up -d
python manage.py load_sample_csv_to_es
set FLOW_REPOSITORY_BACKEND=elasticsearch
python manage.py query_flows --src-ip 10.0.0.1
```

---

## Reflection questions

After each exercise, answer these without looking at code:

1. What would break if you put Elasticsearch queries inside a use case?
2. Why are DTOs returned from use cases instead of domain entities?
3. Where is the only place that should know about `FLOW_REPOSITORY_BACKEND`?
4. What is the difference between a value object and an entity in your NetFlow model?

# РЕВИЗИЯ ОРГАНИЗМА · TH-HZ-02 · 2026-12-01

> **Кто:** Полимат-Хозяин (волна Z-AI, TH-HZ-02). **Мандат Хозяина:** «ДАЙ ОТЧЁТ О СОСТОЯНИИ
> ОРГАНИЗМА=АККАУНТА? ЧТО НЕДОДЕЛАНО? ПО КАЖДОМУ РЕПО!! СОСТАВЬ ДОРОЖНУЮ КАРТУ!!! И ТЗ ВПИШИ
> В НЕДОДЕЛАННОЕ И ЗАДАНИЕ АГЕНТАМ ВСЕГДА ДОДЕЛЫВАТЬ НЕДОДЕЛАНОЕ!!! И ВЫЯВЛЯТЬ И ЗАПИСЫВАТЬ
> ВСЕ КОСЯКИ!!!»
>
> **Скан:** 2026-12-01, окно 16:17–16:40 UTC, живой GitHub API (`/user/repos?type=all`, `/branches`, `/pulls`, `/issues`,
> `/actions/runs`, `/contents`), лимит 5000, использовано ~600. Правило 25 (счёт = триангуляция):
> мои 90 тел (2026-12-01, окно 16:17–16:40 UTC) против 88 у khozyain#7 (скан 11:21 UTC) — дом растёт в течение дня;
> приватных тел 0, форк 1, архив 1. Все числа этого файла вычислены кодом из снапшота API,
> не от руки. Снапшоты и генератор: см. §8.

## 0. Резюме организма

Организм жив и разросся: **90 тел** (было 53 на TH-HZ-01, 2026-11-10), все тела
пушатся сегодня — automate'ы дома (РЁВО-автопилот, pentad, witness, голограмма, revomat)
коммитят каждые часы. За 3 недели дом породил волны TH-R12-01…10, TH-AP-01…14, СЦЕНА·32,
КОЛЛАЖИ, ЕДИНЫЙ СВОД в чтении — канон РЕВО охватывает оформление всех страниц.

Но у роста есть цена — **51 тел из 90 имеют открытые долги (P0)**:

| Показатель | Значение | Источник |
| --- | --- | --- |
| Открытые PR | 23 (все 23 — dependabot) | API pulls open |
| Открытые issues | 34 = 21 дефектов + 13 дублей karta | API issues open |
| Красные прогоны | 83 в 44 телах (окно 10 прогонов) | API actions/runs |
| — из них Pages-класс | 16 в 11 телах | тот же |
| Ветки не-main | 56 в 41 телах (в осн. dependabot-сироты) | API branches |
| Непрочитанных нотификаций | 50 → разряжены тактом TH-HZ-02 | API notifications |
| Незапечатанный ворклог PHOENIX | **81527 байт / 30 записей с 2026-11-10** | Contents API |
| Последняя пломба | №32 (2026-11-10T20:45Z) — ритуал спал 21 день | SEALS.jsonl |

**Системный корень недели** (подтверждаю вывод khozyain#7 живым API): сожжение старого PAT
ослепило внешних писателей (pasichnik PUT 403 — assembly-protocol#1; свиппер нотификаций молчит;
пломбы встали). Внутренние автоматы (GITHUB_TOKEN в Actions) живы — PHOENIX получил 100+ коммитов
за 3 недели. Новый ключ хозяина принят в этой волне только для разовой хирургии; постоянные
секреты автоматов заливает хозяин (их Этап 0).

## 1. Интеграция: не дублируем дом, достраиваем

Сегодня дом уже сам озвучил себя: khozyain#7 (Волны 1–9 + стоячий приказ П1–П6),
repo-doctrine#60 (очередь ДОДЕЛЫВАТЕЛЬ, Этапы 0–5), косяки К-01…К-21 записаны в родные тела,
РЕЕСТР НЕДОДЕЛАННОГО — github-runbook#10, РЕЕСТР-КОСЯКОВ-ИИ — polimat-hub. Эта ревизия —
**слой «по каждому репо»** для тех регистров + три вещи, которые все пропустили:
**пломб-ритуал спал 21 день (§3, КОСЯК-HZ02-01)**, Pages-класс красных как общий корень,
и канон-закон додела (§5) как стоячий приказ в виде тикета 0026 — вписан в недоделанное.

## 2. Недоделанное ПО КАЖДОМУ ТЕЛУ (90 строк, приоритеты P0/P1/P2)

P0 = открытые долги (красные/PR/issue) · P1 = гигиена (ветки-сироты, форк, архив) · P2 = чисто.

| Тело | Приор | Недоделанное → чем чинить | Ветки не-main |
| --- | --- | --- | --- |
| **.github** | P0 | ISS #17 «🛡 ДОЗИОР АККАУНТА · живой осмотр флота»; красные: CodeQL×1 | — |
| **H-PE11-PHOENIX** | P0 | PR #10 (dependabot: слить/закрыть); красные: CodeQL×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github/codeql-action/init-4.39.4 |
| **assembly-protocol** | P0 | ISS #1 «К-17 · fleet-sweep: WITNESS-ABSENT у 14 клет»; красные: pasichnik×2 | — |
| **cell65-host** | P0 | красные: CodeQL×1 | — |
| **code** | P0 | PR #2 (dependabot: слить/закрыть); красные: CodeQL×1; летопись-страж×1; protocol-verify×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions/checkout-7 |
| **combain-v2** | P0 | PR #24 (dependabot: слить/закрыть); ветки не-main: 1 dependabot-сирот; содержательные: hardening/2026-11-10-metadata | dependabot/github_actions/github/codeql-action/autobuild-4.39.4, hardening/2026- |
| **disciplina-myshleniya** | P0 | ISS #2 «КРАСНЫЙ ×3 за день: «манифест разошёлся с фа», #1 «К-14 · «манифест разошёлся с файлами»: PACKA»; красные: дисциплина×6 | — |
| **domovoy** | P0 | PR #6 (dependabot: слить/закрыть); красные: pages build and deployment×1; CodeQL×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github/codeql-action/autobuild-4.39.4 |
| **domovoy-tweaker** | P0 | красные: CodeQL×1; ветки не-main: 1 dependabot-сирот; содержательные: ci-report | ci-report, dependabot/github_actions/github/codeql-action/analyze-4.39.4 |
| **door-zero** | P0 | красные: CodeQL×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions-640176b5ab |
| **edinyy-svod** | P0 | PR #11 (dependabot: слить/закрыть); красные: CodeQL×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions/checkout-7 |
| **ekonomika** | P0 | красные: pages build and deployment×1; CodeQL×1 | — |
| **ekspozicii** | P0 | красные: pages build and deployment×1; CodeQL×1 | — |
| **fond-host** | P0 | красные: CodeQL×1 | — |
| **free-man** | P0 | красные: CodeQL×1; ветки не-main: содержательные: polimat-backup | polimat-backup |
| **github-doctrine** | P0 | PR #6 (dependabot: слить/закрыть); красные: pages build and deployment×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions/checkout-7 |
| **hologram** | P0 | красные: CodeQL×1 | — |
| **index** | P0 | красные: CodeQL×1 | — |
| **inv-automat** | P0 | красные: pages build and deployment×3 | — |
| **invariant-manifest** | P0 | PR #3 (dependabot: слить/закрыть); красные: CodeQL×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions/checkout-7 |
| **karaoke-dream** | P0 | PR #11 (dependabot: слить/закрыть); красные: pages build and deployment×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github/codeql-action/init-4.39.4 |
| **karta** | P0 | PR #1 (dependabot: слить/закрыть); ISS #19 «ОСЛЕП: генератор после регена ≠ API», #18 «ОСЛЕП: генератор после регена ≠ API», #17 «ОСЛЕП: генератор после регена ≠ API» …+ещё11; красные: protocol-verify×1; летопись-страж×1; ФЕНС (gitleaks)×2; CodeQL×2; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions/checkout-7 |
| **kb** | P0 | красные: CodeQL×1 | — |
| **khozyain** | P0 | PR #6 (dependabot: слить/закрыть); ISS #8 «К-22 · молчащий красный архивного тела unive», #7 «ДОРОЖНАЯ КАРТА 2026-12-01 · волны 1–9 с ТЗ ·»; красные: CodeQL×1; .github/workflows/canon-lint.yml×1; github_actions in / for actions/checkout - Update #1744546854×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions/checkout-7 |
| **lean-canon** | P0 | красные: CodeQL×1 | — |
| **lex-domus** | P0 | красные: zhurnal-takt×1 | — |
| **lex-naturae** | P0 | PR #2 (dependabot: слить/закрыть); красные: protocol-verify×1; летопись-страж×1; CodeQL×2; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions/checkout-7 |
| **lfs-core** | P0 | PR #4, #3, #2 (dependabot: слить/закрыть); красные: летопись-страж×1; protocol-verify×1; ci×1; CodeQL×1; ветки не-main: 3 dependabot-сирот | dependabot/github_actions/actions/setup-python-7, dependabot/github_actions/gith |
| **markitdown** | P0 | ISS #2 «ЗОМБИ-ОЧЕРЕДЬ: 2 прогона queued с 20.11, can»; форк: upstream-синк/судьба — решить | — |
| **meta** | P0 | ISS #1 «К-13 · meta-map: push отклонён «fetch first»»; красные: meta-drift×2 | — |
| **mirror-vault** | P0 | ISS #1 «Обещанного три года ждут: СОБРАТЬ-ЗЕРКАЛО.sh»; автоматов нет: подключить witness (Волна 4) | — |
| **neutral-browser** | P0 | ISS #11 «К-15 · CI: MANIFEST_VERIFY=FAIL (15 строк, 1», #5 «Web Platform Tests: единственная объективная»; красные: CI×1 | — |
| **noosetka** | P0 | красные: pages build and deployment×3 | — |
| **polymat-hive** | P0 | ISS #9 «СВЕРКА СВИДЕТЕЛЯ 11/11 · финал»; красные: CodeQL×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github-actions-64dd35ffd5 |
| **polymath-core** | P0 | PR #6 (dependabot: слить/закрыть); красные: CodeQL×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github/codeql-action/autobuild-4.39.4 |
| **polymath-os** | P0 | ISS #55 «К-16 · СТРАЖ КРАСНЫХ: молчащий красный run 4»; ветки не-main: 1 dependabot-сирот; содержательные: gh-pages | dependabot/npm_and_yarn/minor-and-patch-870f092d8e, gh-pages |
| **release-vault** | P0 | PR #7 (dependabot: слить/закрыть); красные: CodeQL×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions/checkout-7 |
| **repo-doctrine** | P0 | ISS #60 «НЕДОДЕЛКИ · очередь ДОДЕЛЫВАТЕЛЬ (скан 01.12», #59 «T24 · пин-дозор: 853 проблемных пинов (2026-», #54 «Бенчмарк оркестрации против LangGraph/CrewAI»; красные: CodeQL×1; ветки не-main: 2 dependabot-сирот | dependabot/github_actions/actions/checkout-7, dependabot/github_actions/actions/ |
| **repo-seed** | P0 | ISS #1 «К-19 · ci.yml: startup_failure (0 джоб) + не»; красные: .github/workflows/ci.yml×1 | — |
| **revo** | P0 | PR #9, #8 (dependabot: слить/закрыть); ветки не-main: 4 dependabot-сирот | dependabot/github_actions/actions/checkout-7, dependabot/github_actions/github/c |
| **rtynbirf** | P0 | ISS #14 «К-21 · ТЕРМИНАЛ РОЯ: красный run 46269429659»; красные: Доктор гейтов — самозажив транзиентов (волна 7)×1; ветки не-main: содержательные: output | output |
| **rtynbirf.github.io** | P0 | красные: CodeQL×1 | — |
| **runtime-protocol** | P0 | красные: CodeQL×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions/checkout-7 |
| **ruvson** | P0 | красные: pages build and deployment×1; CodeQL×1; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github/codeql-action/upload-sarif-4.39.3 |
| **ruvson-lyrics** | P0 | PR #13 (dependabot: слить/закрыть); ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions/checkout-7 |
| **singulyar** | P0 | ISS #91 «ALARM: пин rumu устарел надолго», #90 «К-08 · rumu залочен для штатных писателей: П»; красные: Оракулы дома зелёные (sovereign check)×1; ветки не-main: содержательные: данные-дислокация, склад-полимата, minus-fond | данные-дислокация, склад-полимата, minus-fond |
| **singulyar-a0-audit** | P0 | PR #9, #8, #7 (dependabot: слить/закрыть); ветки не-main: 3 dependabot-сирот | dependabot/github_actions/github/codeql-action/autobuild-4.39.5, dependabot/gith |
| **uace** | P0 | PR #4 (dependabot: слить/закрыть); красные: pages build and deployment×1; CodeQL×1; ветки не-main: 2 dependabot-сирот | dependabot/github_actions/actions/checkout-7.0.1, dependabot/github_actions/gith |
| **uace-polymat** | P0 | красные: pages build and deployment×1; ветки не-main: содержательные: hardening/2026-11-10-metadata | hardening/2026-11-10-metadata |
| **universal-agent** | P0 | красные: Push on main×2; witness of the swarm×3; Graph Update: pip in /. #1740868600×1; Graph Update: pip in /. #1735960183×1; Graph Update: pip in /. #1735645609×1; архив: решить судьбу тела | — |
| **yazyk-skvoz-epohi** | P0 | красные: pages build and deployment×2; ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github-actions-640176b5ab |
| **POLYMATH-ATLAS-GESTALT-CANON** | P1 | ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github-actions-fef1ef3f32 |
| **agryp** | P1 | ветки не-main: содержательные: vitok6-parallel-fork | vitok6-parallel-fork |
| **cell-rs** | P1 | ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github-actions-000715606d |
| **domovenok** | P1 | ветки не-main: 2 dependabot-сирот | dependabot/bun/hookform/resolvers-7.0.3, dependabot/bun/prisma/client-7.10.1 |
| **language-through-the-ages** | P1 | ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github-actions-640176b5ab |
| **polimat-hub** | P1 | ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github-actions-541f32f67e |
| **polymath-atlas** | P1 | ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions/upload-pages-artifact-5 |
| **polymath-gen** | P1 | ветки не-main: 1 dependabot-сирот | dependabot/github_actions/actions-000715606d |
| **polymath-multiagent** | P1 | ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github-actions-e91bde37dc |
| **polymath-stckg-core** | P1 | ветки не-main: содержательные: badges | badges |
| **singulyar-llm** | P1 | ветки не-main: 1 dependabot-сирот | dependabot/github_actions/github-actions-000715606d |
| **cell-swarm** | P2 | чисто — автомат жив | — |
| **commons** | P2 | чисто — автомат жив | — |
| **dogovor** | P2 | чисто — автомат жив | — |
| **domovoy-ritual** | P2 | чисто — автомат жив | — |
| **factum** | P2 | чисто — автомат жив | — |
| **genesis-v05** | P2 | чисто — автомат жив | — |
| **github-runbook** | P2 | чисто — автомат жив | — |
| **global-practice-atlas** | P2 | чисто — автомат жив | — |
| **global-video-platforms-registry** | P2 | чисто — автомат жив | — |
| **linguistic-code** | P2 | чисто — автомат жив | — |
| **meta-layer-kit** | P2 | чисто — автомат жив | — |
| **nemoy-svidetel** | P2 | чисто — автомат жив | — |
| **nous** | P2 | чисто — автомат жив | — |
| **os-forge** | P2 | чисто — автомат жив | — |
| **polimat-task174** | P2 | чисто — автомат жив | — |
| **polymath-atlas-v107** | P2 | чисто — автомат жив | — |
| **polymath-tools-atlas** | P2 | чисто — автомат жив | — |
| **red-thread-debt-audit** | P2 | чисто — автомат жив | — |
| **relomat** | P2 | чисто — автомат жив | — |
| **rent-mechanism-q43** | P2 | чисто — автомат жив | — |
| **rumu** | P2 | чисто — автомат жив | — |
| **ruvson-rse2** | P2 | чисто — автомат жив | — |
| **svobodny-dom** | P2 | чисто — автомат жив | — |
| **task-graph-propagator** | P2 | чисто — автомат жив | — |
| **uace-pml** | P2 | чисто — автомат жив | — |
| **voice-atlas-llm** | P2 | чисто — автомат жив | — |
| **web-evolution-1991-2026** | P2 | чисто — автомат жив | — |
| **windows-chronicle** | P2 | чисто — автомат жив | — |

## 3. Реестр косяков (все выявленные, с ID и способом починки)

| ID | Косяк | Где | Чем чинить | Статус |
| --- | --- | --- | --- | --- |
| КОСЯК-HZ02-01 | **Пломб-ритуал прерван**: пломба №32 (2026-11-10T20:45Z) — далее 30 записей / 81527 б ворклога без единой пломбы, 21 день | H-PE11-PHOENIX | пломба №33 в этом такте + страж пломб (Волна 10) + ст.5 Закона додела | чинится сейчас |
| КОСЯК-HZ02-02 | **50 непрочитанных нотификаций** (CodeQL/pages/PR-комменты) — свиппер ослеп после сожжения старого PAT | аккаунт | разрядка в этом такте + свиппер на новый секрет (Этап 0 repo-doctrine#60) | чинится сейчас |
| КОСЯК-HZ02-03 | **13 дублей ОСЛЕП-issues** (#3–#9, #14–#19) — дозор karta ставит issue без дедупа | karta | Волна 12: фингерпринт перед постановкой; дубли закрыть после зелёной ночи | в волнах |
| КОСЯК-HZ02-04 | **56 не-main веток в 41 теле**: ~47 dependabot-сирот (PR закрыт — ветка брошена) + 9 содержательных | аккаунт | Волна 13: сироты удалить, содержательные — решение владельца | в волнах |
| КОСЯК-HZ02-05 | **23 открытых dependabot-PR висят** 5–12 дней (actions/codeql bumps) | 20 тел | Волна 13: слить годные / закрыть устаревшие, batch с приёмкой | в волнах |
| КОСЯК-HZ02-06 | **nous: 10 закрытых-невлитых PR** (9 dependabot 10-29…11-18 + #26, спасён как #29) — пины стареют молча | nous | Волна 14: перебамп по ADR-0010 (pins.yaml) | в волнах |
| КОСЯК-HZ02-07 | **Pages-класс: 16 красных в 11 телах** — общий корень не назван ни одним регистром | 11 тел | Волна 11: один диагноз на класс | в волнах |
| КОСЯК-HZ02-08 | **pasichnik PUT 403** — внешние писатели без ключа после сожжения старого PAT | assembly-protocol#1 | подтверждено живым API; секреты заливает хозяин (Этап 0) | у дома |
| КОСЯК-HZ02-09 | **Молчащий красный архива**: universal-agent — 8 красных в окне, тело ARCH | universal-agent (К-22) | Волна 15: судьба архива решением владельца | в волнах |
| КОСЯК-HZ02-10 | **mirror-vault — единственное тело без автоматов**, обещанный СОБРАТЬ-ЗЕРКАЛО.sh отсутствует | mirror-vault#1 | Волна 15: собрать или честно закрыть | в волнах |
| КОСЯК-HZ02-11 | **Инструментальный**: house_lib возвращал curl-код вместо HTTP-статуса (маскировал отказы PUT) | волна Z-AI scripts | исправлено в TH-HZ-02 (curl -w %{http_code}) | исправлено |
| КОСЯК-HZ02-12 | **Инструментальный**: raw.githubusercontent отдаёт кеш до ~5 мин — верификация записи по raw врёт | волна Z-AI scripts | верифицировать Contents API; записать в РЕЕСТР-ГРАБЛЕЙ | известен |
| КОСЯК-HZ02-13 | **Исторический**: prefix-сверка пломбы seq=11 (TH-W4-E) не сходится — ранняя правка ворклога (миграция) | H-PE11-PHOENIX | честная метка, не скрывается (TH-HZ-01) | метка |

## 4. Дорожная карта (сводная)

**База — уже в силе (не дублируется):**
- khozyain#7: Волны 1–9 (Замки и писатели → Notify-genome → Карта и сторож → Witness на все
  клетки → Манифесты → Гигиена пинов → ОПИСЬ РАН → Мелкий ремонт → PR экипажей) + приказ П1–П6.
- repo-doctrine#60: Этапы 0–5 (тумблер уведомлений и ротация токенов — Хозяин; красные хвосты;
  rebase/zizmor PR; 1977 code-scanning алертов по классам; аудит 47 защит веток; еженедельный
  дозор недоделок).

**Добавки TH-HZ-02 — Волны 10–15** (полные ТЗ и приёмка: тикет 0026, `tasks/open/`):
Волна 10 пломб-ритуал (P0, начата сейчас) → Волна 11 Pages-класс (P0) → Волна 12 дедуп дозора
(P1) → Волна 13 сироты и PR к нулю (P1) → Волна 14 nous-зависимости (P2) → Волна 15 одиночки
(P2: mirror-vault, universal-agent, markitdown).

**Порядок недели:** Этап 0 (секреты, хозяин) → Волны 1, 10, 11 (P0) → Волны 2–5, 12–13 (P1) →
Волны 6–9, 14–15 (P2). Каждая волна = факт в ворклог + пломба (Закон додела ст.5).

## 5. ТЗ «Закон додела» — стоячий приказ (канон: `docs/genesis/law-completion.md`, тикет 0026)

Стоячий приказ Хозяина: **агенты всегда доделывают недоделанное; выявляют и записывают все косяки.**


гигиену Волны ×10 и Правила 23–27 Дома.

## Статьи

1. **Шаг 0 — сверка недоделанного.** Каждый такт начинается с чтения реестров своего органа:
   открытые PR и issue, красные прогоны за последние 10 прогонов, висячие ветки, `tasks/open`,
   РЕЕСТР НЕДОДЕЛАННОГО (github-runbook#10), очередь ДОДЕЛЫВАТЕЛЬ (repo-doctrine#60),
   РЕЕСТР-КОСЯКОВ-ИИ (polimat-hub).
2. **Найденное недоделанное не переживает такт.** Либо доделай до факта (SHA / зелёный прогон /
   контрольный пересчёт — Правило 25), либо запиши в очередь с приоритетом P0/P1/P2 и мини-ТЗ
   доделки (что, где, чем принимаем). Молчание о найденном = утеря доверия субъекту.
3. **Косяки записываются немедленно и честно.** Свой, чужой, инструментальный — в РЕЕСТР-ГРАБЛЕЙ
   и в ворклог с ID прогона и способом починки. Класс без шрама не закрыт (Правило 24).
   Хвалёная витрина важнее честного хвоста — запрещена (§6.1 governor).
4. **Выход = чистый выход.** «Поработал → сделал → убрал за собой» (теория конечных автоматов):
   0 новых хвостов, ветки-сироты своего PR удалены, свои треды разобраны, UNREAD=0.
5. **Пломба после такта.** Каждая содержательная запись в ворклог H-PE11-PHOENIX закрывается
   пломбой в тот же такт: prev→self, sha256_worklog по факту байтов. Страж пломб (раз в сутки)
   сверяет текущий размер ворклога с bytes последней пломбы; расхождение = issue P0 (это и
   случилось 2026-11-10…12-01: 81 527 байт без пломбы — КОСЯК-HZ02-01).
6. **Дедуп прежде постановки.** Перед issue/тикетом — поиск по фингерпринту дефекта
   (репо + workflow + класс). Урок karta: 13 одинаковых ОСЛЕП-issues — косяк самого дозора.
7. **Массовые действия — только с приёмкой.** Слияния/закрытия/удаления batch'ем исполняются
   по волнам дорожной карты с зелёной приёмкой каждого шага; без приёмки — P1-тикет, не действие.

## Приёмка закона

Закон считается живым, если: (а) очередь repo-doctrine#60 уменьшается от скана к скану;
(б) незапечатанный рост ворклога PHOENIX = 0 между тактами; (в) UNREAD=0 после каждого такта;
(г) каждый новый косяк имеет ID в реестре в день обнаружения.

**Приёмка закона:** очередь repo-doctrine#60 уменьшается от скана к скану · незапечатанный рост
ворклога = 0 между тактами · UNREAD=0 после каждого такта · каждый новый косяк имеет ID в день
обнаружения.

## 6. Что сделано в этом такте (TH-HZ-02, до пломбы №33)

1. Рентген 90 тел живым API (ветки/PR/issue/CI/README/дескрипторы/коммиты), глубокие пробы
   nous (20 тикетов open, 6 done, 10 закрытых-невлитых PR, ветки=[main]) и PHOENIX
   (32 пломбы, цепь self/prev цела, prefix последней сходится).
2. Проверка триангуляции: type=all → 90 тел, приватных 0 (не пропустил ни одного).
3. Этот отчёт влит в канон nous через PR (docs/genesis/organism-revision-th-hz-02.md),
   Закон додела — docs/genesis/law-completion.md, тикет 0026 — в недоделанное (tasks/open).
4. Комментарий-связка в очередь repo-doctrine#60 (per-repo слой указывает на отчёт).
5. Нотификации 50 → 0 (PUT /notifications).
6. Ворклог TH-HZ-02 + пломба №33 — ритуал восстановлен (КОСЯК-HZ02-01 закрывается фактом).

## 7. Честные границы (что НЕ проверено)

- Содержимое секретов репо (METRICS_TOKEN и др.) — недоступно по замыслу; работоспособность
  новых секретов подтверждается только зелёными прогонами после Этапа 0.
- 1977 code-scanning алертов — не разбирал (Этап 3 дома), посчитал только красные прогоны.
- Содержательные ветки не читал построчно (9 шт.) — только перечень.
- Не трогал чужие волны и авто-коммиты (§3 реестра); слияния dependabot — Волна 13, batch
  с приёмкой, а не рывком в этой волне.

## 8. Метод и воспроизводимость

Снапшот: `/user/repos?type=all&per_page=100` (90) → на каждое тело `/branches`, `/pulls?state=open`,
`/issues?state=open`, `/contents/`, `/actions/workflows`, `/actions/runs?per_page=10`,
`/commits?per_page=1`; глубокие пробы: nous tasks/{open,done}, pulls closed, AGENTS.md,
PHOENIX SEALS.jsonl + worklog (префикс-сверка sha256). Пломбы проверены цепью prev→self (32/32)
и префиксом последнего seal. Все выводы — сырой API; числа кодом; скрипты волны:
survey → deep2 → report_calc → report_md → push → seal (Z-AI scripts, волна TH-HZ-02).
Верификация записей — Contents API, не raw-кеш (КОСЯК-HZ02-12).

#!/usr/bin/env python3
"""Страж формата иммунитета (К-30, nous#32): каждая запись .secret-immunity-ignore
несёт ОСНОВАНИЕ + ВЛАДЕЛЕЦ + ДАТУ ПЕРЕСМОТРА. Иммунитет без основания =
будущая настоящая утечка пройдёт молча. Fail-closed: нарушение = exit 1.
Приёмка ТЗ волны 16 тикета 0026 (nous#32).
"""
import sys

PATH = '.secret-immunity-ignore'
REQ = ('ОСНОВАНИЕ', 'ВЛАДЕЛЕЦ', 'ДАТА ПЕРЕСМОТРА')

def main():
    try:
        text = open(PATH, encoding='utf8').read()
    except OSError as e:
        print(f'FAIL: файл не прочитан: {e}')
        return 1
    cur = None          # индекс текущей записи
    lit_seen = False    # литерал встречен в текущей записи
    have = {k: False for k in REQ}
    n_lit = 0
    problems = []
    for ln, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if not s:
            continue
        if s.startswith('# --- запись'):
            # закрыть предыдущую запись
            if lit_seen:
                for k in REQ:
                    if not have[k]:
                        problems.append(f'строка {ln}: предыдущая запись без {k}')
            cur = ln; lit_seen = False
            have = {k: False for k in REQ}
            continue
        if s.startswith('#'):
            for k in REQ:
                if s.upper().startswith(k) or (k + ':') in s.upper():
                    have[k] = True
            continue
        # строка-литерал (регэксп)
        lit_seen = True; n_lit += 1
    if lit_seen:
        for k in REQ:
            if not have[k]:
                problems.append(f'последняя запись (литерал {n_lit}) без {k}')
    if n_lit == 0:
        problems.append('в файле нет ни одной строки-литерала (пустой иммунитет — тоже состояние, проверить формат)')
    if problems:
        print('СТРАЖ ИММУНИТЕТА: НАРУШЕНИЯ:')
        for p in problems:
            print('  -', p)
        return 1
    print(f'СТРАЖ ИММУНИТЕТА: OK · {n_lit} записей, каждая несёт основание/владельца/дату')
    return 0

if __name__ == '__main__':
    sys.exit(main())

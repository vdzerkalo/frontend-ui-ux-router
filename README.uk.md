# Frontend UI/UX Router

Один скіл для ШІ-агента, який сам обирає потрібний дизайн-скіл під завдання: побудувати екран, спростити шлях користувача, додати анімацію, провести аудит чи рев'ю. Замість приблизно 40 скілів агент читає один потрібний.

Роутер універсальний: для будь-якого проєкту, веб чи мобільного. Своїх кольорів, токенів і бренду він не має. Якщо в проєкті є власна дизайн-система, головна вона.

## Встановлення

1. Завантажте в спільну теку агентів:

```sh
git clone https://github.com/vdzerkalo/frontend-ui-ux-router.git ~/.agents/skills/frontend-ui-ux-router
```

2. **Codex, Antigravity, Gemini CLI** читають цю теку самі, нічого робити не треба. За документацією, Cursor і Grok Build теж.

3. **Claude Code** теку `.agents` не читає (перевірено за документацією 25.12.2026). Йому потрібне посилання:

```sh
mkdir -p ~/.claude/skills
ln -s ~/.agents/skills/frontend-ui-ux-router ~/.claude/skills/frontend-ui-ux-router
```

4. Для лендингів, за бажанням (близько 122 МБ):

```sh
~/.agents/skills/frontend-ui-ux-router/scripts/fetch-taste-skill.sh
```

5. Відкрийте нову сесію агента. Виклик у Claude Code: `/frontend-ui-ux-router`, у Codex: `$frontend-ui-ux-router`, в інших назвіть скіл у запиті.

Команди для Windows і встановлення в один проєкт: [README.md](README.md#install).

## Автозавантаження вимкнене

Скіл працює лише тоді, коли його викликали. Щоб агент обирав його сам:

- Claude Code: видаліть рядок `disable-model-invocation: true` у `SKILL.md`;
- Codex: поставте `allow_implicit_invocation: true` в `agents/openai.yaml`.

Gemini CLI питає дозвіл перед кожним запуском скіла, а повністю вимикається командою `/skills disable frontend-ui-ux-router`. В Antigravity документованого вимикача немає: він може взяти скіл сам.

## Оновлення внутрішніх скілів

Попросіть агента: «онови внутрішні скіли frontend-ui-ux-router». Він має діяти за [`SECURITY-UPDATES.md`](SECURITY-UPDATES.md): спершу перевірка безпеки, потім копіювання. Перевірка зменшує ризик, але не дає повної гарантії.

## Ліцензія

Роутер і власні частини: MIT. Внутрішні скіли належать їхнім авторам: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

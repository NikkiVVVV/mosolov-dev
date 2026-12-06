# mosolov.dev

Рабочий адрес: https://mosolov.dev/money/ . HTTPS проверен 10 ноября 2026; сертификат GitHub approved, Enforce HTTPS включён.

GitHub: https://github.com/NikkiVVVV/mosolov-dev . Pages публикует docs/ из main. Корень ведёт на money/.

Исходники: /Users/nomosolov/Documents/ChatGPT/Фан-пет/outputs/coin-toss. При обновлении копировать только index.html, app.js, assets/, vendor/ в docs/money/.

## DNS и восстановление

Локальная резервная копия: dns/README.md. В папке dns/ хранятся все четыре записи Porkbun до/после изменений, снимки интерфейса, публичные DNS-ответы, настройки GitHub Pages и результат проверки. Папка исключена из Git; пароли, cookies и ключи не сохранены.

Поддомен links.mosolov.dev использует отдельный репозиторий mosolov-links. Его запись не менялась.

Проверены HTTPS и все семь ресурсов по содержимому; мобильный Chrome 390×844: рисунки монеты, бросок, приземление, переключение темы. Реальный iPhone отдельно не тестировался.

## Игра в фишки

Адрес: https://mosolov.dev/bita/ . Исходники: outputs/pokemon-pogs, публикация: docs/bita/. Файлы index.html, app.js, dynamics.js, style.css, assets/, vendor/. Локальные Three.js и Rapier, без внешних CDN. Проверка: node outputs/pokemon-pogs/tests/physics.mjs. 72 сценария с разными начальными стопками, 1/2/6/12 фишек и тремя силами удара прошли 10.11.2026.

/bita, второй сценарий: стартовая неровная стопка из 4 фишек, осмотр всей стопки, зарядка и подброс, удар о стол и верхняя камера. Дизайн контролов и верхний бар взяты из /money. Сканы Pokémon, Mortal Kombat 3, Turtles из Play CAPS; источники в docs/bita/assets/caps/manifest.json. Проверка новой механики: tests/stack-physics.mjs в исходном проекте; 72 сочетания прошли.

/bita, 11.11.2026: тонкая парящая стопка, удар только вниз, компактный разлёт, номера выигранных фишек и перелёт в сохраняемую нижнюю коллекцию. Все три кнопки 56 px высотой, подпись количества удалена. Добавлены Cheetos Chester (4 рисунка и скан оборота). Актуальная проверка: tests/downward-physics.mjs в исходном проекте, 72 случая прошли.

/bita, v4 (11.11.2026): разбор верхней и следующих фишек пальцем после удара; ручной сбор после осмотра; верхняя коллекция скрыта до удара текущего раунда. Удержание поднимает стопку, камера из выбранного ракурса уходит наверх, свет закреплён в сцене. 44 проверенных скана (25 новых). Остаток стопки сохраняет конкретные рисунки.

## /bita · 2026-11-13, v15
Фишки не фиксируются на ребре: проверка наклона перед завершением раунда и sleep, сопротивление качению, выход из подпирания границей. Наборы и сохранения прежние. Проверены 27 стартов на ребре и четыре у границ, 24 удара 4–25, смешанные материалы и восемь слабых ударов. Версия кэша 20261113-edge15. Концепты новых упаковок остаются только в исходном проекте.

## /bita · 2026-11-13, v17
Выбранная голографическая пачка Prism Burst открывается свайпом и выпускает пять настоящих игровых фишек. Дальнейшая загрузка небольшими случайными партиями. Jelly UI деформирует нативные кнопки; Electric Logo из React Bits даёт растущее электричество без перекраски серой поверхности. Заряд временно затемняет сцену и после удара возвращает выбранную тему. Лицензии и сведения об адаптации в docs/bita/vendor/.
Земное ускорение при диаметре 42,4 мм, разные отскок и звук пластика/картона; более быстрая непрерывная смена слоя биты. Тени светлее, мягче при подъёме, карта кэшируется в покое. Проверены земная шкала и отскок, 26 путей биты, 31 старт на ребре/у границ, 24 сценария ударов, смешанные стопки и слабые удары. Локально 390×844: свайп, пять фишек, смена биты, заряд и разлёт 25, возврат light; ошибок JS/GLSL нет. Кэш 20261113-pack17.

## /bita · 2026-11-13, v18
По отзыву пользователя ускорение уменьшено до .72 от v17, согласованно со скоростями и затуханием. Подъём зарядки 1.5×power^1.8 вместо .85×power², усилен контактный вращающий импульс. Электричество сильнее; автоматического затемнения нет. Каждый вход начинает в light, переключатель работает вручную в сеансе.
Пачка открывается только справа налево, без стрелки и чёрной плоскости. Пять реальных моделей уходят вверх вправо, затем после исчезновения упаковки по одной падают справа в стопку. Вступление 1.12 с, вход 600 мс с шагом 75 мс.
Проверки: 24 сценария ударов, 31 старт с ребра/у границ, 4 смешанные стопки, 8 слабых ударов, разные отскоки материалов. Локально 390×844 проверены оба направления свайпа, новая последовательность, заряд 25 фишек 6.2 с, завершение, ручная тема и возврат light после обновления. JS/GLSL errors нет. Кэш 20261113-flow18. Коллекция и /money сохранены.

## /bita · 2026-11-13, v19
Верх упаковки изгибается по сетке вокруг линии разрыва и показывает серебристый оборот. Открытие замедлено до 2.3 с, вход пяти фишек справа до 800 мс. Интро использует непрозрачный фон темы и восстанавливает прозрачный игровой проход после завершения; мобильная чёрная вспышка в проверочном браузере не появилась, физический iPhone отдельно недоступен.
Вернул сильное временное затемнение при удержании с возвратом выбранной темы после отпускания. Восемь более длинных дуг Electric Logo расходятся по разным направлениям. Кнопки заменены на фиолетовое матовое стекло по пользовательским скриншотам: зерно, светлая кромка, белый текст, смещение текстуры вместе с мембраной Jelly. Размеры сохранены; дополнительных WebGL-контекстов нет.
Игровой коэффициент гравитации .56 вместо .72, согласованные скорости и затухание. Пройдены 24 сценария ударов, 31 старт с ребра/у границ, 4 смешанные стопки, 8 слабых ударов, отскоки материалов и 26 путей биты. Локально 390×844 проверены открытие и 25 фишек с удержанием 6.4 с, затемнение и возврат light; ошибок JS/GLSL нет. Кэш 20261113-glass19. Коллекция и /money сохранены.

## /bita · 2026-11-13, v20
Фишки выходят раньше, из-за передней стенки упаковки. Светлый фон немного темнее. На мобильном нижние кнопки 64 px, gap 8 px, bottom 20 px с учётом safe area. Подписи Hit/Again/Done/Back и доступная навигация на английском. Переключатель темы заменён выигранными фишками справа, в одной строке с Telegram-аватаркой.
Молнии набирают полную визуальную мощность за 2 с, затемнение примерно за 2.4 с; сила удара и перегрузка сохраняют 7 с. Разряды учитывают новые размеры кнопки и границы окна.
± активны в разлёте/выдаче наград; нажатия применяются после завершения. Исправлен первый клик из результата. Проверены 390×844 и 320×740, отсутствие переполнения, размеры и Y-выравнивание хедера. Во время удара + не потерялся: выиграна 1, сохранение 16→17, состав 5−1+1=5. Первый минус из следующего результата 5−1 выигранная−1 удалённая=3. JS/GLSL errors нет. Физические параметры/наборы и /money не менялись. Кэш 20261113-mobile20.

## /bita · 2026-11-13, v21
Добавлена неброская сетка точек на настоящей 3D-плоскости стола. Масштаб, наклон и поворот задаёт игровая камера; один лёгкий shader pass без новых текстур или физических тел.
Размер постера и 3D-упаковки теперь общий, с резервированной пропорцией 2:3, плавным появлением и небольшим начальным отгибом. Свайп продолжается с приоткрытой позы. Повторного setSize при неизменных размерах нет. Первый вход 390×844: 19 измерений — все 326×489 px.
Manrope из Google Fonts хранится локально вместе с SIL OFL; старые шрифты сохранены для печати на оборотах. Мобильные кнопки 72 px, gap 4 px, приглушённое фиолетовое стекло, подписи Strike/Restack. Веер выигрыша: те же 36 px, что аватарка, сдвиг 14 px между фишками, анимация прилетает в переднюю.
Проверены 390×844 и 320×740: появление/открытие, реальный поворот сетки с камерой, Strike, награда в веере, Restack без удара и возврат камеры. Font loaded=true, JS/GLSL errors нет. Физика, наборы и сохранения не менялись. Кэш 20261113-table21.

## /bita · 2026-11-13, v25
Левая панель и выбор биты удалены. Одна синяя бита немного выступает слева из стопки. Вертикальный жест по видимой стопке меняет слой, отпускание вставляет биту; пустой стол и горизонтальный жест до удара не вращают сцену. Старый зазор закрывается после выхода биты; быстрый разворот продолжает текущую траекторию. После удара сохранены разбор фишек и restack без удара. Камера возвращается в исходный ракурс. Наборы и сохранения не менялись. Кэш 20261113-insert25.

## 2026-11-14 · Монетка: три тарифа / фишки: карусель

/money/: разово 26 ₽, месяц 199 ₽, год 799 ₽. Горизонтальные ценники со сравнением прежних 99 ₽, 799 ₽ и 7 990 ₽ для годового плана. Чёрная кнопка и нейтральный стиль; третья попытка, счётчик и ссылка Т-Банка сохранены. CSS 20261114-pricing10b.

/bita/: светлая шторка с горизонтальным веером, крупным 3D-центром, соседями и названием/серией/материалом. Свайпы и стрелки листают, вертикальные жесты вращают; просмотр зациклен. Нижней сетки нет. Сохранения, физика и игровой бар прежние; новые концепты бара пока только в исходном проекте. Кэш 20261114-carousel26.

Уточнение: годовой ценник 7 990 ₽ → 799 ₽; выбранный тариф поднят мягкой тенью, без рамки.

Latest UI update: /money uses pricing11 with a larger selected plan. /bita uses collection27, no close button, and unique won designs / 102 available designs.

Current UI versions: /bita hud29 (collection/share/showcase28), /money pricing12. See CHANGELOG for the slammer mode, share links and updated payment tray.

Current /bita controls: plastic31, three-key ruby panel. The existing charge renderer receives the complete .controls outline.

## 2026-11-14 · Glass controls v33

- Restrained glass tray: upright cropped slammer, minus, plus, black strike/restack. No rubber deformation.
- Available slammers emerge as discs behind the tray. The active button changes tint; selecting a design replaces the actual 3D body and material during extraction.
- Thin left layer pointer appears only in slammer mode. Strike closes placement immediately and retains whole-tray lightning and charge dimming.
- Verified placement controller tests, switching to purple, layer 2 → 5, strike from placement, no browser errors. Physics and collection remain unchanged.

## 2026-11-14 · v34 · Slammer controls and result impacts

- Smaller upright slammer on the lower-left of a fully rounded raised glass key. Active mode uses a seated gray fill and inner shadow, without a purple border.
- Centered overlapping 84 px slammer choices; the selected disc rises to the front. Rounded layer handle moved farther left, with the same 48 px drag target.
- Electric Logo keeps its viewport canvas and power-dependent reach. Blue/purple/black follow the actual selected slammer; dark strokes retain opacity instead of becoming invisible.
- Replaced the horizontal result banner with a center impact and an actual local Lottie vector burst (Agnis Design, Burst stars animation). Player: lottie-web 5.13.0 SVG light, MIT. Asset/license/source in assets/effects and vendor/THIRD-PARTY.md. No third-party runtime requests.
- Result tiers: 1–2 nice, 3–4 wow, 5–7 super, 8–25 epic. Zero is monochrome miss; overload is monochrome overload, before individual reward reveals. Reduced motion uses a short fade without the burst.
- Checked tier boundaries and overload precedence; placement tests pass. Browser 508×987: centered selector, design replacement, layer drag 2→3, whole-tray black lightning, normal strike and 7.2-second overload, then restack available. Lottie SVG renders 162 paths; no JS/GLSL errors. Local preview fixture is not published.

## 2026-11-14 · v35 · Plain slammer key and strike feedback

- Removed the slammer key's persistent selected fill/border/shadow and aria-pressed; it is a disclosure button with aria-expanded only.
- Explicit rounded clipping on slammer and strike keys, including WebKit and the small-screen radius.
- Enlarged the layer handle to a 56 px target / 48 px visible SVG. A subtle dashed SVG link ends at the chosen layer on the stack and follows camera projection. The SVG hidden attribute is toggled explicitly.
- Every strike press closes placement before checking the assembly guard. During assembly an open selector still accepts that press and closes without triggering an unsafe hit.
- Strike gets an immediate 520 ms inner energy streak, plus a pulsing lower glow while charging. Color follows the chosen slammer; existing unrestricted whole-bar lightning remains. Reduced motion gets a short fade.
- Placement tests and syntax checks pass. Browser 508×987: layer drag 2→5, short strike closes selector/guide, immediate strike during restack also closes both without an extra hit; no JS/GLSL errors.

## 2026-11-14 · v36 · Bitcount aluminium console

- Removed the slammer button. Three slammers remain peeking above the tray after intro, including after a strike. Tapping any disc opens the separated row and layer-placement mode; choosing another swaps the actual body/material. Strike collapses the row and hides the layer handle/guide.
- Three-column minus / plus / strike console. Satin brushed aluminium adjust keys, dark anodized-metal strike, translucent frosted-plastic tray. Larger 76 px keys (68 px on narrow screens).
- Actual Bitcount variable font, OFL, self-hosted WOFF2 subset (11,216 bytes), no font CDN requests. Per-character diode flicker on press and while charging; reduced motion disables flicker. Existing whole-tray lightning and result effects preserved.
- Syntax and slammer-placement tests pass. Browser 508×987: visible collapsed row, tap to expand, purple selection, layer 2→5, 1.7 s strike and collapse with still-visible slammers; no JS/GLSL errors.


## 2026-12-06 · Павленко: тест для согласования
- /pavlenkolaw-test/ — отдельная основная адаптивная версия сайта юридического бюро. Название вкладки: «Павленко — юридическое бюро · тест».
- Источник: /Users/nomosolov/Documents/Codex/2026-10-23/pavlenko-law/outputs/pavlenkolaw-netlify/dist. Пути ресурсов адаптированы под подкаталог.
- Домен pavlenkolaw.ru, DNS и почта не изменяются. В тесте meta robots noindex,nofollow.

# Изменения

## 2026-11-10
Подготовлена отдельная публикация для mosolov.dev, исправлены текстуры сторон, добавлены темы и ссылка на канал.

## 2026-11-10 · Домен подключён
- ALIAS корня изменён с pixie.porkbun.com на nikkivvvv.github.io; добавлен CNAME www на тот же адрес. links и wildcard сохранены.
- GitHub выпустил сертификат mosolov.dev до 08.02.2027, HTTPS принудительно включён.
- Сохранены полные таблицы DNS и инструкция в локальной dns/, исключённой из Git.
- Публичные HTML и все ресурсы совпали с локальными; мобильный браузер проверен.

## 2026-11-10 · Компактные элементы и тема портфолио
- Кнопка броска на мобильном опущена к нижнему краю с отступом 64 px, скругление 16 px.
- Шрифт Golos Text и лицензия скопированы из портфолио, подключены локально.
- Верхний аватар 28 px и иконка темы 20 px, зоны касания сохранены 44 px.
- Переключатель солнце/луна и круговая волна View Transitions перенесены из портфолио; предусмотрен reduced motion и fallback.
- Тема меняет направление основного/заполняющего света, интенсивность и поворот окружения монеты.
- Проверено в Chrome 390×844: обе темы, переключение, бросок; ошибок консоли нет.

## 2026-11-10 · Заряд, левитация и приземление
- Заряд: видимая дрожь до 7–9 px и наклон до 0,12 rad, нарастание от времени удержания.
- До броска монета медленно вращается (около 70 секунд на оборот) и левитирует на 4 px. После падения остаётся на столе.
- Отдельная стадия приземления 1350 ms: опора на ребро по нормали диска, два коротких отскока, ускоряющееся затухающее покачивание. Это управляемая анимация жёсткого диска, без движка динамики.
- Контейнер темы имеет постоянную подложку, обводку и тень в обеих темах.
- Idle отрисовывается до 30 fps и останавливается в скрытой вкладке; reduced motion отключает левитацию и дрожь.
- Проверены длинное удержание, приземление и повторный бросок в Chrome 390×844; ошибок консоли нет.

## 2026-11-10 · Зависание на ребре
- После затухания ручной инерции добавлено плавное выравнивание через quaternion slerp за 550 ms к ближайшей стороне с небольшим наклоном.
- Отмена/потеря захвата указателя тоже завершает вращение выравниванием. Новый жест и бросок прерывают выравнивание.
- Левитация, заряд, бросок и приземление сохранены.

## 2026-11-10 · Непрерывное ручное вращение
- Устранена причина разворота на ребре: изменение Euler.y через 90° конфликтовало с обратным преобразованием quaternion→Euler при draw().
- Ручной жест, инерция и медленное вращение в покое используют quaternion premultiply вокруг экранных осей, не накапливают углы Эйлера.
- Регрессионная проверка фактической функции: по 720 шагов в обе стороны, с quaternion copy как при отрисовке; нормаль совпала с непрерывным поворотом, погрешность <1e-9.
- Жесты вправо/влево проверены в Chrome 390×844, ошибок консоли нет. Макет оплаты и сайт не смешивались: paywall остаётся только в чате.

## 2026-11-10 · Шторка оплаты перед третьим броском
- Первые два запуска бесплатные; перед третьим открывается native dialog с нижней шторкой. Учтены кнопка, клавиатура и свайп. Простое вращение не расходует броски.
- Счётчик tossesThisPage хранится только в памяти и сбрасывается полной перезагрузкой.
- Два тарифа: «Подписка на месяц», 799 ₽, и «Разовая оплата», 99 ₽ за один бросок. Выбранный тариф выделен обводкой, без смены заливки.
- Без крестика и подзаголовка; CTA «К оплате» открывает https://tbank.ru/cf/lb4ghThXln в новой вкладке. Цена не передаётся ссылке, оплата и доступ автоматически не подтверждаются.
- Модалка блокирует фон и останавливает idle отрисовку. Escape закрывает окно; новая попытка вновь открывает его.
- Аватар в шапке увеличен до 36 px согласно согласованному макету.

## 2026-11-10 — /bita/
- Добавлена мобильная игра в фишки с покемонами, битой, управлением жестом и удержанием, коллекцией и сменой темы.
- Проверены 72 сценария физики Rapier; столкновение, завершение хода, границы, отсутствие провала, перевороты.
- Подготовлены только игровые файлы и лицензии; локальные скриншоты и тесты не публикуются.

## 2026-11-10 — /bita, неровная стопка
- Отдельная бита заменена подбросом всей стопки по уточнённому сценарию пользователя.
- Начальная стопка 4 фишки, камера сбоку и осмотр пальцем, падающее справа добавление, ± по сторонам «Бить».
- Камера поднимается только после удара; результаты остаются видимыми до следующего действия.
- Реальные сканы 15 старых фишек Pokémon, MK3, Turtles; картонные волнистые края.
- Проверены 72 случая новой физики; бар, кнопки, темы и свет согласованы с монеткой.

## 2026-11-11 — /bita, подвес и коллекция
- Убрана подпись количества; кнопки одинаковой высоты 56 px, ± 56×56 px.
- Фишки втрое тоньше, стопка висит с тенью внизу. Удар сразу вниз, без предварительного подъёма, разлёт уменьшен.
- Цифровые метки 1, 2, 3… и автосбор выигранных фишек вниз в локальную коллекцию.
- Cheetos Chester: четыре скана и настоящий оборот, файлы проверены декодированием.
- Пройдены 72 случая физики; проверены мобильные размеры 320 и 390 px, сбор, сохранение и просмотр коллекции.

## 2026-11-11 — /bita v4, разбор слоёв
- Выбор верхней видимой фишки raycast и перетаскивание по столу с сохранением стороны. Следующие слои открываются после её перемещения.
- Зарядка поднимает всю стопку и усиливает удар; переход камеры из текущего ракурса наверх, освещение не привязано к камере.
- Коллекция перенесена вверх и скрыта до удара. Ручное «Забрать» даёт время рассмотреть и разобрать фишки.
- 44 скана: добавлены знакомые Pokémon, MK3 и Cheetos. Разные поверхности пластика и картона, рисунок виден при добавлении фишки.
- 72 проверки физики с зарядкой прошли; разбор верхней и нижней фишки проверен в браузере.

## 2026-11-11 · /bita v5
Separate insertable plastic slammer (three authentic designs), vertical layer control, 40-cap stack, sequential 3D prize reveals and rotatable won-cap viewer. Original collection storage preserved. Physics validated at 4/12/24/40 caps, three slammer layers and two powers (24 scenarios); downward strike regression passes. Source: ../pokemon-pogs.

## 2026-11-11 · /bita v7
Automatic sequential prizes, header icon without count, larger bottom-sheet images, left layer pointer without copy. Seven-second charge limit with overload scatter; “Ещё раз” after impact. Stronger vertical bounce and slammer response; tighter render/collider envelope and contact skin. Added 16 Sonic/Dragon Ball Z/Space Jam scans (60 designs total). Validated 24 slammer and 12 downward scenarios, local 7.5-second overload, automatic award and no console errors. Cache version bounce7.

## 2026-11-12 · /bita v8
118 designs: added selected Batman, Power Rangers, Digimon, Street Fighter II and Mad Monster Light (The Mask excluded). WebP copies and shared reverse textures; originals retained locally. Contact tolerances, cylinder shapes and CCD refined; smaller flight timestep, reduced idle stepping, speed limits. Non-intersecting display poses with restoration of physical trajectories, velocity and orientation; residual separation before freezing result. Added contact and display regressions up to 40 discs. Browser connection unavailable during this update; numerical tests and public file verification used.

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

## 2026-11-14 · Collection progress and larger selected plan

- Coin: enlarge the selected plan and its ticket, keeping the raised surface and shadow.
- Pogs: remove the close button; retain handle/backdrop/Escape dismissal. Show distinct won designs / playable catalog total instead of carousel position.
- Local checks: radio selection moves the enlargement; collection progress stays fixed while paging; no new model or physics changes.

## 2026-11-14 · Game HUD, slammer mode and collection sharing

- Flat strategy-style bar: grouped minus/slammer/plus, separate impact-arrow strike. Retain the electric effect; remove frosted-glass button rendering.
- Slammer mode reveals three real designs and a left layer pointer, lowers the camera, and hides immediately when strike starts. Strike commits the requested slot even during insertion. Material profiles follow the selected design; flight physics is unchanged.
- Larger light collection sheet, centered progress, tighter metadata, horizontal close/share actions and directional model transitions. Share links open an exact read-only collection without overwriting ownership.
- Coin pricing tray has more top/bottom padding around the selected plan.
- Checks: collection link round trips/filtering; insertion/reversal/interrupt controller tests; real drag 2 → 5, blue → purple swap and strike; copied collection link opens the same set. Local mobile UI checked at 390×844.

- Share routing: use the native share sheet on touch devices; desktop copies the exact collection link. This also keeps sharing useful inside desktop embedded browsers. App cache hud29b, sheet cache collection28b.

## 2026-11-14 · Result wipe

- A violet wow/lightning wipe plays before individual rewards when at least three caps flip. Overload uses a gray oops variant before returning to restack.
- One 1.25-second continuous DOM animation, reduced-motion fade, no new renderer. Flight physics and the existing controls are unchanged.
- Checked win thresholds 0/1/2/3/4/25, overload precedence and both visual variants in the local preview.

## 2026-11-14 · Ruby soft-touch control panel

- Straight black panel with consistent inset padding, light plastic minus/plus keys and a central ruby impact diamond. Four-pixel key travel on press.
- Existing electric shader traces the entire panel; charge dimming and win/overload transitions are retained.
- Removed slammer-design controls. Fixed blue slammer remains movable by the left layer pointer or a direct vertical stack gesture before a strike.
- Checked layer controller tests, cap addition, layer 2 → 6 and a real 2.1-second strike with panel-wide arcs; no JS/GLSL errors.

- Collection follow-up: remove top counter/handle, reduce sheet to 680 px and cap to 384 px. Each incoming cap starts on its reverse, turns to the artwork in the swipe direction, then pauses before idle rotation. Reduced motion skips the turn; dragging interrupts it. App/CSS plastic32, collection/showcase reveal32.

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

## 2026-12-06 · /pavlenkolaw-test/
Добавлена отдельная согласованная основная версия сайта бюро Павленко: веб, планшет и мобилка; CSS-фон, отдельная фигура, исправленные якоря, компактный чекап и заставка 100dvh. Ресурсы и внутренние страницы локализованы под подкаталог; noindex. Остальные разделы не менялись.

TEXTS: dict[str, dict[str, str]] = {
    "uk": {
        "welcome": (
            "Вітаємо у <b>Soloway Client & Estimate Bot</b>!\n\n"
            "Цей бот допомагає клієнтам та менеджерам <b>SoloWay Technologies</b>:\n"
            "• подавати та відстежувати заявки на розробку ПЗ;\n"
            "• розраховувати орієнтовний бюджет у USD, EUR та UAH за актуальним курсом НБУ;\n"
            "• отримувати довідку щодо напрямів роботи компанії.\n\n"
            "Оберіть потрібний розділ у меню нижче:"
        ),
        "help": (
            "<b>Доступні команди:</b>\n"
            "/start — запуск бота та головне меню\n"
            "/menu — показати клавіатуру меню\n"
            "/help — довідка по командах\n"
            "/cancel — скасувати поточну дію\n"
            "/admin — панель адміністратора (для менеджерів)\n\n"
            "Усі основні функції доступні через кнопки меню."
        ),
        "btn_new_request": "📝 Подати заявку",
        "btn_my_requests": "📋 Мої заявки",
        "btn_calculator": "💰 Калькулятор вартості",
        "btn_services": "ℹ️ Послуги та контакти",
        "btn_language": "🌐 Мова: UA / EN",
        "btn_cancel": "❌ Скасувати",
        "action_cancelled": "Дію скасовано. Повернення до головного меню.",
        "lang_changed": "Мову інтерфейсу змінено на <b>українську</b>.",
        "services_info": (
            "<b>SoloWay Technologies</b> — ІТ-компанія повного циклу розробки ПЗ.\n\n"
            "<b>Основні напрями:</b>\n"
            "• <b>Web Development</b> — корпоративні сайти, SPA (React/TypeScript), SaaS-платформи;\n"
            "• <b>Mobile Development</b> — кросплатформні додатки (React Native, Flutter);\n"
            "• <b>UI/UX Design</b> — прототипування, дизайн-системи у Figma;\n"
            "• <b>QA & Testing</b> — ручне та автоматизоване тестування.\n\n"
            "<b>Контакти:</b>\n"
            "м. Івано-Франківськ, Україна\n"
            "Email: info@soloway.tech\n"
            "Графік роботи: Пн–Пт, 09:00–18:00"
        ),
        "req_enter_title": "Введіть коротку <b>назву проєкту</b> (від 3 до 100 символів):",
        "req_title_invalid": "Назва має містити від 3 до 100 символів. Спробуйте ще раз:",
        "req_choose_service": "Оберіть <b>категорію послуги</b>:",
        "req_enter_desc": "Опишіть задачу та ключові вимоги до проєкту (мінімум 10 символів):",
        "req_desc_invalid": "Опис занадто короткий (мінімум 10 символів). Додайте трохи деталей:",
        "req_enter_budget": "Вкажіть орієнтовний <b>бюджет у USD</b> (числом, наприклад <code>1500</code>):",
        "req_budget_invalid": "Введіть коректне додатне число (наприклад, <code>2000</code>):",
        "req_created": (
            "✅ <b>Заявку №{req_id} успішно створено!</b>\n\n"
            "<b>Проєкт:</b> {title}\n"
            "<b>Категорія:</b> {service}\n"
            "<b>Бюджет:</b> ${budget:,.0f}\n"
            "<b>Статус:</b> {status}\n\n"
            "Переглянути або змінити її можна у розділі «Мої заявки»."
        ),
        "no_requests": "У вас поки немає створених заявок. Натисніть «📝 Подати заявку», щоб створити першу.",
        "your_requests_list": "<b>Ваші заявки ({count}):</b>\nНатисніть на заявку, щоб переглянути деталі, відредагувати або видалити її:",
        "req_not_found": "Заявку не знайдено або її вже видалено.",
        "req_details": (
            "<b>Заявка №{id}</b>\n"
            "<b>Проєкт:</b> {title}\n"
            "<b>Категорія:</b> {service}\n"
            "<b>Опис:</b> {description}\n"
            "<b>Бюджет:</b> ${budget:,.0f}\n"
            "<b>Статус:</b> {status}\n"
            "<b>Створено:</b> {created_at}"
        ),
        "btn_edit_desc": "✏️ Змінити опис",
        "btn_edit_budget": "💵 Змінити бюджет",
        "btn_delete_req": "🗑 Видалити",
        "btn_back_list": "⬅️ До списку",
        "edit_desc_prompt": "Введіть новий <b>опис</b> для заявки №{req_id} (мінімум 10 символів):",
        "edit_desc_done": "✅ Опис заявки №{req_id} оновлено.",
        "edit_budget_prompt": "Введіть новий <b>бюджет у USD</b> для заявки №{req_id} (числом):",
        "edit_budget_done": "✅ Бюджет заявки №{req_id} оновлено.",
        "delete_confirm": "Ви впевнені, що хочете видалити заявку <b>№{req_id}</b>?",
        "btn_confirm_yes": "✅ Так, видалити",
        "btn_confirm_no": "↩️ Ні, залишити",
        "req_deleted": "🗑 Заявку №{req_id} видалено.",
        "calc_choose_service": "<b>Калькулятор вартості проєкту</b>\n\nКрок 1/2. Оберіть тип проєкту:",
        "calc_choose_complexity": "Крок 2/2. Оберіть рівень складності проєкту:",
        "calc_result": (
            "📊 <b>Орієнтовна оцінка проєкту</b>\n\n"
            "<b>Тип:</b> {service}\n"
            "<b>Складність:</b> {complexity}\n"
            "<b>Орієнтовний термін:</b> {weeks} тиж.\n\n"
            "<b>Орієнтовна вартість:</b>\n"
            "• <b>${usd:,.0f} USD</b>\n"
            "• <b>€{eur:,.0f} EUR</b>\n"
            "• <b>{uah:,.0f} грн (UAH)</b>\n\n"
            "<i>Курс НБУ на {rate_date}: 1 USD = {usd_rate:.2f} грн, 1 EUR = {eur_rate:.2f} грн{fallback_note}</i>"
        ),
        "calc_fallback_note": " (резервний курс)",
        "btn_create_from_calc": "📝 Оформити заявку з цим бюджетом",
        "admin_denied": "⛔ У вас немає прав адміністратора. Додайте свій Telegram ID у ADMIN_IDS в .env.",
        "admin_panel": (
            "🛠 <b>Панель адміністратора SoloWay</b>\n\n"
            "Усього користувачів: <b>{users_count}</b>\n"
            "Усього заявок: <b>{req_count}</b>\n\n"
            "Оберіть дію:"
        ),
        "btn_admin_all_req": "📋 Усі заявки клієнтів",
        "btn_admin_export_csv": "📤 Експорт у CSV",
        "admin_no_requests": "У базі даних ще немає жодної заявки.",
        "admin_requests_header": "<b>Усі заявки в системі ({count}):</b>\nОберіть заявку для зміни статусу:",
        "admin_status_updated": "✅ Статус заявки №{req_id} змінено на <b>{status}</b>.",
        "admin_csv_caption": "Експорт заявок станом на {dt} (усього записів: {count}).",
        "svc_web": "Web-розробка",
        "svc_mobile": "Мобільний додаток",
        "svc_uiux": "UI/UX Дизайн",
        "svc_qa": "QA / Тестування",
        "cmp_mvp": "Базовий (MVP)",
        "cmp_standard": "Стандартний",
        "cmp_enterprise": "Складний (Enterprise)",
        "st_new": "Нова",
        "st_in_progress": "В роботі",
        "st_resolved": "Завершена",
        "st_rejected": "Відхилена",
    },
    "en": {
        "welcome": (
            "Welcome to <b>Soloway Client & Estimate Bot</b>!\n\n"
            "This bot helps clients and managers of <b>SoloWay Technologies</b>:\n"
            "• submit and track software project requests;\n"
            "• estimate budgets in USD, EUR, and UAH using live NBU exchange rates;\n"
            "• explore company services and contacts.\n\n"
            "Choose an option from the menu below:"
        ),
        "help": (
            "<b>Available commands:</b>\n"
            "/start — launch bot & main menu\n"
            "/menu — show main keyboard\n"
            "/help — commands help\n"
            "/cancel — cancel current action\n"
            "/admin — manager admin panel\n\n"
            "All core actions are available via menu buttons."
        ),
        "btn_new_request": "📝 New Request",
        "btn_my_requests": "📋 My Requests",
        "btn_calculator": "💰 Cost Calculator",
        "btn_services": "ℹ️ Services & Contacts",
        "btn_language": "🌐 Language: UA / EN",
        "btn_cancel": "❌ Cancel",
        "action_cancelled": "Action cancelled. Returned to main menu.",
        "lang_changed": "Interface language switched to <b>English</b>.",
        "services_info": (
            "<b>SoloWay Technologies</b> — full-cycle software development company.\n\n"
            "<b>Core Services:</b>\n"
            "• <b>Web Development</b> — corporate websites, SPA (React/TypeScript), SaaS;\n"
            "• <b>Mobile Development</b> — cross-platform apps (React Native, Flutter);\n"
            "• <b>UI/UX Design</b> — prototyping and Figma design systems;\n"
            "• <b>QA & Testing</b> — manual and automated testing.\n\n"
            "<b>Contacts:</b>\n"
            "Ivano-Frankivsk, Ukraine\n"
            "Email: info@soloway.tech\n"
            "Working hours: Mon–Fri, 09:00–18:00"
        ),
        "req_enter_title": "Enter a short <b>project title</b> (3 to 100 characters):",
        "req_title_invalid": "Title must be between 3 and 100 characters. Please try again:",
        "req_choose_service": "Select a <b>service category</b>:",
        "req_enter_desc": "Describe your project goals and key requirements (min 10 characters):",
        "req_desc_invalid": "Description is too short (min 10 characters). Add more details:",
        "req_enter_budget": "Enter estimated <b>budget in USD</b> (number, e.g. <code>1500</code>):",
        "req_budget_invalid": "Please enter a valid positive number (e.g. <code>2000</code>):",
        "req_created": (
            "✅ <b>Request #{req_id} created successfully!</b>\n\n"
            "<b>Project:</b> {title}\n"
            "<b>Category:</b> {service}\n"
            "<b>Budget:</b> ${budget:,.0f}\n"
            "<b>Status:</b> {status}\n\n"
            "You can view or edit it in «My Requests»."
        ),
        "no_requests": "You have no requests yet. Tap «📝 New Request» to create your first one.",
        "your_requests_list": "<b>Your requests ({count}):</b>\nSelect a request to view details, edit, or delete it:",
        "req_not_found": "Request not found or already deleted.",
        "req_details": (
            "<b>Request #{id}</b>\n"
            "<b>Project:</b> {title}\n"
            "<b>Category:</b> {service}\n"
            "<b>Description:</b> {description}\n"
            "<b>Budget:</b> ${budget:,.0f}\n"
            "<b>Status:</b> {status}\n"
            "<b>Created at:</b> {created_at}"
        ),
        "btn_edit_desc": "✏️ Edit description",
        "btn_edit_budget": "💵 Edit budget",
        "btn_delete_req": "🗑 Delete",
        "btn_back_list": "⬅️ Back to list",
        "edit_desc_prompt": "Enter a new <b>description</b> for request #{req_id} (min 10 characters):",
        "edit_desc_done": "✅ Description for request #{req_id} updated.",
        "edit_budget_prompt": "Enter a new <b>budget in USD</b> for request #{req_id}:",
        "edit_budget_done": "✅ Budget for request #{req_id} updated.",
        "delete_confirm": "Are you sure you want to delete request <b>#{req_id}</b>?",
        "btn_confirm_yes": "✅ Yes, delete",
        "btn_confirm_no": "↩️ No, keep it",
        "req_deleted": "🗑 Request #{req_id} deleted.",
        "calc_choose_service": "<b>Project Cost Calculator</b>\n\nStep 1/2. Choose project type:",
        "calc_choose_complexity": "Step 2/2. Choose project complexity:",
        "calc_result": (
            "📊 <b>Estimated Project Quote</b>\n\n"
            "<b>Type:</b> {service}\n"
            "<b>Complexity:</b> {complexity}\n"
            "<b>Estimated timeline:</b> {weeks} weeks\n\n"
            "<b>Estimated cost:</b>\n"
            "• <b>${usd:,.0f} USD</b>\n"
            "• <b>€{eur:,.0f} EUR</b>\n"
            "• <b>{uah:,.0f} UAH</b>\n\n"
            "<i>NBU rate ({rate_date}): 1 USD = {usd_rate:.2f} UAH, 1 EUR = {eur_rate:.2f} UAH{fallback_note}</i>"
        ),
        "calc_fallback_note": " (fallback rate)",
        "btn_create_from_calc": "📝 Submit request with this budget",
        "admin_denied": "⛔ Admin access required. Add your Telegram ID to ADMIN_IDS in .env.",
        "admin_panel": (
            "🛠 <b>SoloWay Admin Panel</b>\n\n"
            "Total users: <b>{users_count}</b>\n"
            "Total requests: <b>{req_count}</b>\n\n"
            "Select an action:"
        ),
        "btn_admin_all_req": "📋 All client requests",
        "btn_admin_export_csv": "📤 Export to CSV",
        "admin_no_requests": "No requests found in the database yet.",
        "admin_requests_header": "<b>All requests ({count}):</b>\nSelect a request to update its status:",
        "admin_status_updated": "✅ Status for request #{req_id} changed to <b>{status}</b>.",
        "admin_csv_caption": "Requests export as of {dt} (total records: {count}).",
        "svc_web": "Web Development",
        "svc_mobile": "Mobile App",
        "svc_uiux": "UI/UX Design",
        "svc_qa": "QA / Testing",
        "cmp_mvp": "Basic (MVP)",
        "cmp_standard": "Standard",
        "cmp_enterprise": "Complex (Enterprise)",
        "st_new": "New",
        "st_in_progress": "In Progress",
        "st_resolved": "Resolved",
        "st_rejected": "Rejected",
    },
}


def t(lang: str, key: str, **kwargs) -> str:
    lang_dict = TEXTS.get(lang, TEXTS["uk"])
    template = lang_dict.get(key, TEXTS["uk"].get(key, key))
    return template.format(**kwargs) if kwargs else template


def all_button_variants(key: str) -> list[str]:
    return [d[key] for d in TEXTS.values() if key in d]

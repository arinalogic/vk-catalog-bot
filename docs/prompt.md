# GOAL
Create a VKontakte community bot with a service catalog for a fictional ceramics studio "Глина и свет".
The bot must have: a main menu, a list of services, a price list, a description of each service, and a "Contact manager" button.
This is a simple MVP: no payments, no database, no AI answers.

# TECH STACK
- Python 3.11, Windows, PowerShell
- vkbottle with Long Poll (no own server). Use the current vkbottle API. Before writing code, read the official docs: https://vkbottle.readthedocs.io/ru/latest/high-level/bot/
- python-dotenv: read the token from the environment variable VK_TOKEN (stored in .env)
- The service catalog is stored in a separate JSON file

# STEPS
1. First ask me clarifying questions (plan mode). Do not start writing code until I confirm the plan.
2. Create files: bot.py, config.py, keyboards.py, services.py, services.json, requirements.txt, .env.example, README.md
3. services.json contains 5 fictional services (name, price, short description), all texts in Russian:
   - Мастер-класс по лепке, 2500 руб.
   - Занятие на гончарном круге, 3500 руб.
   - Роспись готового изделия, 1800 руб.
   - Детский мастер-класс, 1500 руб.
   - Обжиг изделия, 600 руб.
   Write a short fictional description for each (1-2 sentences).
4. Main menu buttons: "Услуги", "Прайс-лист", "Связаться с менеджером".
5. "Услуги": show the services as buttons. After choosing one, show its description and price, with a "Главное меню" button.
6. "Прайс-лист": one message with all services and prices.
7. "Связаться с менеджером": a message asking to write to the community messages. Do not put any phone number or email.
8. The "Начать" button and the first message show a greeting and the main menu.
9. Any unknown text: a short hint and the main menu.

# OUTPUT
- All files listed above in the project root
- README.md in Russian: what the bot does, how to install and run it on Windows (venv, pip install, .env, python bot.py)
- Short comments in Russian for each function

# RULES
- Do NOT open, read or print the .env file. Do not ask me for the token.
- Do NOT run shell commands and do NOT install packages: I will do it myself. Do not create the virtual environment.
- No secrets in code or README. The token only comes from VK_TOKEN. Do not log the token.
- If a vkbottle method is deprecated in the current docs, use the recommended one.
- Keep the project small and simple, no extra files and no extra features.
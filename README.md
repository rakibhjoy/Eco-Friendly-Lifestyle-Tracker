<div align="center">

# 🌍 Eco-Friendly Lifestyle Tracker

### Track your carbon footprint. Adopt greener habits. Save the planet.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Django](https://img.shields.io/badge/Django-4.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://djangoproject.com)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.x-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)](https://tailwindcss.com)
[![Chart.js](https://img.shields.io/badge/Chart.js-4.4-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white)](https://chartjs.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

<br/>

**EcoTracker** is a full-stack Django web application that helps users **track**, **analyze**, and **reduce** their personal carbon footprint across travel, food, and energy consumption — powered by AI suggestions, gamification, and interactive charts.

<br/>

[📖 User Manual](USER_MANUAL.md) · [🐛 Report Bug](https://github.com/your-username/eco-friendly-tracker/issues) · [💡 Request Feature](https://github.com/your-username/eco-friendly-tracker/issues)

</div>

---

## 📸 Screenshots

<div align="center">
<table>
<tr>
<td align="center"><b>🏠 Dashboard</b></td>
<td align="center"><b>📊 Charts</b></td>
</tr>
<tr>
<td><img src="static/images/screenshot-dashboard.png" alt="Dashboard" width="400"/></td>
<td><img src="static/images/screenshot-charts.png" alt="Charts" width="400"/></td>
</tr>
<tr>
<td align="center"><b>🏅 Badges</b></td>
<td align="center"><b>📈 Reports</b></td>
</tr>
<tr>
<td><img src="static/images/screenshot-badges.png" alt="Badges" width="400"/></td>
<td><img src="static/images/screenshot-reports.png" alt="Reports" width="400"/></td>
</tr>
</table>
</div>

> 💡 *Replace the placeholder paths above with actual screenshots after running the app.*

---

## ✨ Features

### 🔐 Authentication & Profiles
- User registration, login, logout
- Password reset via email
- Editable profiles with avatar upload, bio, location, and eco goal selection
- Tracking streak counter

### 📊 Interactive Dashboard
- Real-time CO₂ summary cards (Today / Week / Month / All Time)
- Dynamic line, doughnut, and bar charts (Chart.js) with Week/Month/Year toggle
- Quick stats overview (total entries, eco points, streak, badges)

### 🚗 Travel Tracker
- 9 transport modes (car, bus, train, bike, walk, plane, electric car, motorcycle, carpool)
- Auto-calculated CO₂ using scientific emission factors (kg CO₂/km)
- Real-time CO₂ preview on forms
- Search, filter by mode, pagination

### 🍽️ Food Tracker
- 13 food categories (beef, lamb, pork, chicken, fish, dairy, eggs, vegetables, fruits, grains, legumes, vegan meal, vegetarian meal)
- CO₂ per serving with meal type tagging (breakfast, lunch, dinner, snack)
- Real-time CO₂ preview on forms
- Search, filter by category, pagination

### ⚡ Energy Tracker
- 5 energy types (electricity, natural gas, water, heating oil, propane)
- Dynamic unit labels (kWh, m³, liters)
- CO₂ auto-calculation per unit consumed
- Search, filter by type, pagination

### 🤖 AI-Powered Suggestions
- Personalized eco tips based on your tracked patterns
- Analyzes car usage ratio, meat consumption, electricity levels
- Category-specific and general recommendations with impact estimates

### 🏆 Gamification
- **12 Badges** across 4 tiers (Bronze → Silver → Gold → Platinum)
- **Challenges** with deadlines, targets, progress bars, and point rewards
- **Leaderboard** with podium for top 3, full ranking table, and social sharing

### 📈 Reports & PDF Export
- 6-month trend analysis with line and stacked bar charts
- Month-over-month comparison with % change indicator
- Detailed monthly breakdown table
- One-click **PDF report export** (xhtml2pdf)

### 📱 Responsive Design
- Mobile-friendly with hamburger menu
- Tailwind CSS utility-first styling
- Smooth animations and transitions

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python 3.10+, Django 4.2 |
| **Frontend** | HTML5, Tailwind CSS (CDN), JavaScript ES6+ |
| **Charts** | Chart.js 4.4 |
| **Icons** | Font Awesome 6.5 |
| **Database** | SQLite3 (dev) / PostgreSQL (prod) |
| **PDF Export** | xhtml2pdf + ReportLab |
| **Image Handling** | Pillow |
| **Form Rendering** | django-widget-tweaks |

---

## 📁 Project Structure

```
Eco_friendly Tracker/
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── USER_MANUAL.md               # Detailed user manual
├── db.sqlite3                   # SQLite database (auto-generated)
│
├── eco_tracker/                 # Django project configuration
│   ├── __init__.py
│   ├── settings.py              # Settings (apps, DB, auth, static/media)
│   ├── urls.py                  # Root URL routing
│   ├── wsgi.py
│   └── asgi.py
│
├── accounts/                    # User auth & profile management
│   ├── models.py                # UserProfile (OneToOne with User)
│   ├── signals.py               # Auto-create profile on User creation
│   ├── forms.py                 # Registration, Login, Profile forms
│   ├── views.py                 # Register, Login, Logout, Profile, Password Reset
│   ├── urls.py
│   ├── admin.py
│   └── apps.py
│
├── tracker/                     # CO₂ tracking for travel, food, energy
│   ├── models.py                # TravelEntry, FoodEntry, EnergyEntry
│   ├── forms.py                 # Entry forms with validation
│   ├── views.py                 # Full CRUD + search/filter/pagination
│   ├── urls.py
│   ├── admin.py
│   └── apps.py
│
├── dashboard/                   # Main dashboard, charts API, reports
│   ├── ai_suggestions.py        # AI suggestion engine
│   ├── views.py                 # Dashboard home, chart API, reports, PDF export
│   ├── urls.py
│   ├── models.py
│   ├── admin.py
│   └── apps.py
│
├── gamification/                # Badges, challenges, leaderboard
│   ├── models.py                # Badge, UserBadge, Challenge, UserChallenge
│   ├── badge_engine.py          # Auto badge evaluation logic
│   ├── views.py                 # Badges, Challenges, Join, Leaderboard
│   ├── urls.py
│   ├── admin.py
│   ├── apps.py
│   └── management/
│       └── commands/
│           └── seed_data.py     # Seed 12 badges + 5 challenges
│
├── templates/                   # Django HTML templates
│   ├── base.html                # Base layout (nav, footer, messages)
│   ├── accounts/                # Auth templates (8 files)
│   ├── dashboard/               # Dashboard, reports, PDF (3 files)
│   ├── tracker/                 # CRUD templates for all trackers (7 files)
│   └── gamification/            # Badges, challenges, leaderboard (3 files)
│
├── static/                      # Static assets
│   ├── css/custom.css           # Custom styles, animations, print styles
│   ├── js/charts.js             # Chart.js rendering logic
│   ├── js/main.js               # Mobile menu, animations, date defaults
│   └── images/                  # Image assets
│
└── media/                       # User-uploaded files (avatars)
```

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.10+** installed ([download](https://python.org/downloads/))
- **pip** (comes with Python)
- **Git** (optional, for cloning)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/eco-friendly-tracker.git
cd eco-friendly-tracker

# 2. Create virtual environment
python -m venv .venv

# 3. Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run migrations
python manage.py migrate

# 6. Seed badges & challenges
python manage.py seed_data

# 7. Create admin user
python manage.py createsuperuser

# 8. Start the server
python manage.py runserver
```

### Access the App

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/ | Main application |
| http://127.0.0.1:8000/admin/ | Admin panel |
| http://127.0.0.1:8000/accounts/register/ | Registration page |
| http://127.0.0.1:8000/accounts/login/ | Login page |

---

## 📦 Dependencies

```
Django>=4.2,<5.0          # Web framework
Pillow>=10.0              # Image processing (avatars)
xhtml2pdf>=0.2.11         # HTML to PDF conversion
reportlab>=4.0            # PDF generation engine
django-widget-tweaks>=1.5 # Template form rendering
```

Install all with: `pip install -r requirements.txt`

---

## 🌿 CO₂ Emission Factors

### Travel (kg CO₂ per km)

| Mode | Factor | Source |
|------|--------|--------|
| Car | 0.210 | Average passenger car |
| Bus | 0.089 | Public transit bus |
| Train | 0.041 | Electric/diesel rail |
| Bicycle | 0.000 | Zero emissions |
| Walking | 0.000 | Zero emissions |
| Airplane | 0.255 | Commercial aviation |
| Electric Car | 0.053 | Battery electric vehicle |
| Motorcycle | 0.103 | Average motorcycle |
| Carpool | 0.105 | Shared car (2 people) |

### Food (kg CO₂ per serving)

| Category | Factor |
|----------|--------|
| Beef | 6.61 |
| Lamb | 5.84 |
| Pork | 1.72 |
| Chicken | 1.26 |
| Fish | 1.34 |
| Dairy | 1.05 |
| Eggs | 0.53 |
| Grains & Rice | 0.51 |
| Vegetarian Meal | 0.85 |
| Vegan Meal | 0.45 |
| Fruits | 0.22 |
| Vegetables | 0.17 |
| Legumes | 0.16 |

### Energy (kg CO₂ per unit)

| Type | Unit | Factor |
|------|------|--------|
| Electricity | kWh | 0.233 |
| Natural Gas | m³ | 2.000 |
| Water | m³ | 0.344 |
| Heating Oil | liters | 2.680 |
| Propane | liters | 1.510 |

---

## 🏅 Badge System

| Badge | Tier | Requirement | Points |
|-------|------|-------------|--------|
| 🌱 First Step | 🥉 Bronze | 1 entry | 10 |
| 🌿 Green Beginner | 🥉 Bronze | 7 days + 5 entries | 25 |
| 📅 Consistent Tracker | 🥉 Bronze | 14 unique days | 30 |
| 🚴 Bike Champion | 🥈 Silver | 10 bike/walk trips | 40 |
| 🥗 Vegan Warrior | 🥈 Silver | 20 plant-based meals | 40 |
| 💡 Energy Saver | 🥈 Silver | 15 energy entries | 40 |
| 🔥 Streak Master | 🥈 Silver | 7-day streak | 50 |
| 🔍 Eco Explorer | 🥈 Silver | 25 total entries | 50 |
| 🧠 Carbon Conscious | 🥇 Gold | 50+ entries | 75 |
| 🦸 Eco Hero | 🥇 Gold | 30 unique days | 100 |
| 🌍 Planet Protector | 💎 Platinum | 100 entries | 200 |
| 👑 Eco Legend | 💎 Platinum | 200 entries + 60 days | 300 |

---

## 🧪 Running Tests

```bash
# Run all tests
python manage.py test

# Run tests for a specific app
python manage.py test accounts
python manage.py test tracker
python manage.py test dashboard
python manage.py test gamification
```

---

## 🚢 Deployment Checklist

For production deployment:

- [ ] Set `DEBUG = False` in `settings.py`
- [ ] Generate a strong `SECRET_KEY` (use `django.core.management.utils.get_random_secret_key()`)
- [ ] Switch to PostgreSQL: update `DATABASES` in settings
- [ ] Set `ALLOWED_HOSTS` to your domain
- [ ] Configure `STATIC_ROOT` and run `python manage.py collectstatic`
- [ ] Set up a real email backend (SMTP)
- [ ] Use Gunicorn as the WSGI server
- [ ] Set up Nginx as a reverse proxy
- [ ] Enable HTTPS with SSL certificates
- [ ] Set security headers: `SECURE_SSL_REDIRECT`, `CSRF_COOKIE_SECURE`, `SESSION_COOKIE_SECURE`

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/amazing-feature`
3. **Commit** your changes: `git commit -m "Add amazing feature"`
4. **Push** to the branch: `git push origin feature/amazing-feature`
5. **Open** a Pull Request

### Contribution Ideas

- 🌐 Add multi-language support (i18n)
- 📊 Add more chart types and analytics
- 🔔 Push notification reminders
- 🏠 Smart home integration (IoT energy data)
- 📱 Progressive Web App (PWA) support
- 🤖 Integration with real AI/ML models for predictions
- 🗺️ Map visualization for travel entries
- 📧 Weekly email digest reports

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2026 EcoTracker

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🙏 Acknowledgments

- [Django](https://djangoproject.com/) — The web framework for perfectionists with deadlines
- [Tailwind CSS](https://tailwindcss.com/) — Utility-first CSS framework
- [Chart.js](https://chartjs.org/) — Simple yet flexible JavaScript charting
- [Font Awesome](https://fontawesome.com/) — Icon library
- [xhtml2pdf](https://xhtml2pdf.readthedocs.io/) — HTML to PDF conversion
- CO₂ emission factors sourced from [Our World in Data](https://ourworldindata.org/) and [DEFRA](https://www.gov.uk/government/organisations/department-for-environment-food-rural-affairs)

---

<div align="center">

### 🌍 Making the world greener, one step at a time. 🌱

Built with ❤️ and ♻️

**[⬆ Back to Top](#-eco-friendly-lifestyle-tracker)**

</div>

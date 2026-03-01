# 📖 EcoTracker — User Manual

> **Eco-Friendly Lifestyle Tracker**  
> Version 1.0 · Last Updated: March 2026

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [System Requirements](#2-system-requirements)
3. [Installation & Setup](#3-installation--setup)
4. [Getting Started](#4-getting-started)
   - [Creating an Account](#41-creating-an-account)
   - [Logging In](#42-logging-in)
   - [Navigating the App](#43-navigating-the-app)
5. [Dashboard](#5-dashboard)
   - [CO₂ Summary Cards](#51-co₂-summary-cards)
   - [Charts & Visualizations](#52-charts--visualizations)
   - [AI Suggestions](#53-ai-suggestions)
   - [Quick Stats](#54-quick-stats)
6. [Travel Tracker](#6-travel-tracker)
   - [Logging a Trip](#61-logging-a-trip)
   - [Editing & Deleting Entries](#62-editing--deleting-entries)
   - [Searching & Filtering](#63-searching--filtering)
7. [Food Tracker](#7-food-tracker)
   - [Logging a Meal](#71-logging-a-meal)
   - [Understanding Food CO₂](#72-understanding-food-co₂)
8. [Energy Tracker](#8-energy-tracker)
   - [Logging Energy Usage](#81-logging-energy-usage)
   - [Energy Types & Units](#82-energy-types--units)
9. [Gamification](#9-gamification)
   - [Badges & Achievements](#91-badges--achievements)
   - [Challenges](#92-challenges)
   - [Leaderboard](#93-leaderboard)
10. [Reports & PDF Export](#10-reports--pdf-export)
11. [Profile Management](#11-profile-management)
12. [Admin Panel](#12-admin-panel)
13. [Troubleshooting & FAQ](#13-troubleshooting--faq)

---

## 1. Introduction

**EcoTracker** is a web application that helps you track, analyze, and reduce your personal carbon footprint. It covers three major emission categories:

| Category | What It Tracks |
|----------|---------------|
| 🚗 **Travel** | Daily commutes, trips, flights — CO₂ per kilometer |
| 🍽️ **Food** | Meals & servings — CO₂ per food category |
| ⚡ **Energy** | Electricity, gas, water usage — CO₂ per unit consumed |

The app provides **real-time dashboards**, **AI-powered suggestions**, **gamification** (badges, challenges, leaderboards), and **PDF report exports** to help you stay motivated on your eco-friendly journey.

---

## 2. System Requirements

| Requirement | Minimum |
|------------|---------|
| Python | 3.10 or higher |
| Web Browser | Chrome, Firefox, Edge, Safari (modern versions) |
| Operating System | Windows 10+, macOS 10.15+, Linux (Ubuntu 20.04+) |
| Disk Space | ~50 MB (excluding virtual environment) |
| RAM | 512 MB+ |

---

## 3. Installation & Setup

### Step 1: Clone or Download the Project

```bash
cd your-projects-folder
git clone https://github.com/your-username/eco-friendly-tracker.git
cd eco-friendly-tracker
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

| OS | Command |
|----|---------|
| **Windows (CMD)** | `.venv\Scripts\activate` |
| **Windows (PowerShell)** | `.venv\Scripts\Activate.ps1` |
| **Windows (Git Bash)** | `source .venv/Scripts/activate` |
| **macOS / Linux** | `source .venv/bin/activate` |

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Database Migrations

```bash
python manage.py migrate
```

### Step 5: Seed Initial Data (Badges & Challenges)

```bash
python manage.py seed_data
```

### Step 6: Create a Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to enter a username, email, and password.

### Step 7: Start the Development Server

```bash
python manage.py runserver
```

Open your browser and visit: **http://127.0.0.1:8000/**

---

## 4. Getting Started

### 4.1 Creating an Account

1. Navigate to **http://127.0.0.1:8000/accounts/register/**
2. Fill in the registration form:
   - **First Name** & **Last Name**
   - **Username** (unique)
   - **Email** (unique)
   - **Password** (must meet Django's password requirements: 8+ characters, not entirely numeric, not too common)
3. Click **"Create Account 🌍"**
4. You'll be automatically logged in and redirected to the Dashboard.

### 4.2 Logging In

1. Navigate to **http://127.0.0.1:8000/accounts/login/**
2. Enter your **username** and **password**
3. Click **"Sign In"**
4. Forgot your password? Click **"Forgot your password?"** to receive a reset email (check your console/terminal in development mode).

### 4.3 Navigating the App

The **top navigation bar** provides access to all features:

| Menu Item | Description |
|-----------|-------------|
| 🏠 **Dashboard** | Main overview with CO₂ stats, charts, and AI suggestions |
| 🚗 **Track → Travel Tracker** | Log and manage travel entries |
| 🍽️ **Track → Food Tracker** | Log and manage food/meal entries |
| ⚡ **Track → Energy Tracker** | Log and manage energy usage entries |
| 🏅 **Badges** | View all available badges and your earned ones |
| 🏆 **Challenges** | Join and track eco challenges |
| 📊 **Leaderboard** | Compare your progress with other users |
| 📈 **Reports** | Monthly trends and PDF export |
| 👤 **Profile** (user menu) | Edit your profile and settings |

> **Mobile Users**: Tap the ☰ hamburger menu icon to access navigation on smaller screens.

---

## 5. Dashboard

The Dashboard is your central hub. It loads automatically after login.

### 5.1 CO₂ Summary Cards

Four cards at the top show your CO₂ emissions:

| Card | Time Period |
|------|------------|
| 📅 **Today** | Emissions logged today |
| 📊 **This Week** | Monday through today |
| 📈 **This Month** | 1st of the month through today |
| 🌍 **All Time** | Total lifetime emissions |

Each card breaks down emissions into **Travel**, **Food**, and **Energy** sub-totals.

### 5.2 Charts & Visualizations

- **Carbon Footprint Trends** (line chart): Shows daily CO₂ over time. Toggle between **Week**, **Month**, and **Year** views using the buttons.
- **CO₂ Breakdown** (doughnut chart): Visual split between Travel, Food, and Energy. Center shows total CO₂.
- **Category Charts** (bar charts): Individual bar charts for Travel, Food, and Energy showing daily patterns.

### 5.3 AI Suggestions

The 🤖 **AI Suggestions** panel provides up to 4 personalized eco tips based on your tracked data:

- If you drive a lot → you'll see transit/biking suggestions
- If you eat a lot of red meat → you'll see plant-based alternatives
- If your electricity usage is high → you'll see energy-saving tips

Tips include an **impact estimate** (e.g., "Can save up to 0.63 kg CO₂ per trip").

### 5.4 Quick Stats

At the bottom of the dashboard:

| Stat | Description |
|------|-------------|
| **Total Entries** | Number of entries across all trackers |
| **Eco Points** | Points earned from badges and challenges |
| **Day Streak** | Consecutive days of tracking |
| **Badges Earned** | Number of badges unlocked |

---

## 6. Travel Tracker

### 6.1 Logging a Trip

1. Navigate to **Track → Travel Tracker** or click **"🚗 Log Travel"** on the Dashboard
2. Click **"Log Travel"** button
3. Fill in the form:
   - **Date**: Select the date of travel (defaults to today)
   - **Travel Mode**: Choose from the dropdown:

     | Mode | CO₂ Factor (kg/km) |
     |------|-------------------|
     | Car | 0.210 |
     | Bus | 0.089 |
     | Train | 0.041 |
     | Bicycle | 0.000 |
     | Walking | 0.000 |
     | Airplane | 0.255 |
     | Electric Car | 0.053 |
     | Motorcycle | 0.103 |
     | Carpool | 0.105 |

   - **Distance (km)**: Enter the distance traveled
   - **Notes** (optional): Add any notes
4. The **CO₂ Preview** box shows the estimated emission in real-time as you fill the form
5. Click **"Save Entry"**

### 6.2 Editing & Deleting Entries

- **Edit**: Click the ✏️ pencil icon next to any entry → modify fields → click **"Save Entry"**
- **Delete**: Click the 🗑️ trash icon → confirm on the deletion page → click **"Yes, Delete"**

### 6.3 Searching & Filtering

- **Search**: Type keywords in the search box (searches travel mode and notes)
- **Filter by Mode**: Use the dropdown to show only entries for a specific travel mode
- Click **"Search"** to apply filters

---

## 7. Food Tracker

### 7.1 Logging a Meal

1. Navigate to **Track → Food Tracker**
2. Click **"Log Food"**
3. Fill in the form:
   - **Date**: Date of the meal
   - **Meal Type**: Breakfast, Lunch, Dinner, or Snack
   - **Food Category**: Choose from:

     | Category | CO₂ Factor (kg/serving) |
     |----------|------------------------|
     | Beef | 6.61 |
     | Lamb | 5.84 |
     | Pork | 1.72 |
     | Chicken | 1.26 |
     | Fish | 1.34 |
     | Dairy Products | 1.05 |
     | Eggs | 0.53 |
     | Grains & Rice | 0.51 |
     | Vegetarian Meal | 0.85 |
     | Full Vegan Meal | 0.45 |
     | Fruits | 0.22 |
     | Vegetables | 0.17 |
     | Legumes & Beans | 0.16 |

   - **Servings**: Number of servings (default: 1)
   - **Notes** (optional)
4. CO₂ preview updates in real-time
5. Click **"Save Entry"**

### 7.2 Understanding Food CO₂

- **Red meats** (beef, lamb) have the highest CO₂ per serving
- **Plant-based** options (vegan meals, vegetables, legumes) are the lowest
- Swapping one beef meal for a vegan meal saves approximately **6.16 kg CO₂**

---

## 8. Energy Tracker

### 8.1 Logging Energy Usage

1. Navigate to **Track → Energy Tracker**
2. Click **"Log Energy"**
3. Fill in the form:
   - **Date**: Date of usage
   - **Energy Type**: Select the type
   - **Usage Amount**: Enter the quantity (unit label updates dynamically based on type)
   - **Notes** (optional)
4. Click **"Save Entry"**

### 8.2 Energy Types & Units

| Energy Type | Unit | CO₂ Factor (kg/unit) |
|------------|------|---------------------|
| Electricity | kWh | 0.233 |
| Natural Gas | m³ | 2.000 |
| Water | m³ | 0.344 |
| Heating Oil | liters | 2.680 |
| Propane | liters | 1.510 |

---

## 9. Gamification

### 9.1 Badges & Achievements

EcoTracker includes **12 badges** across 4 tiers:

| Badge | Tier | Requirement | Points |
|-------|------|-------------|--------|
| 🌱 First Step | Bronze | Log your first entry | 10 |
| 🌿 Green Beginner | Bronze | 7 days tracking + 5 entries | 25 |
| 📅 Consistent Tracker | Bronze | Track for 14 unique days | 30 |
| 🚴 Bike Champion | Silver | 10 bike/walk trips | 40 |
| 🥗 Vegan Warrior | Silver | 20 vegan/plant meals | 40 |
| 💡 Energy Saver | Silver | 15 energy entries | 40 |
| 🔥 Streak Master | Silver | 7-day tracking streak | 50 |
| 🔍 Eco Explorer | Silver | Log 25 total entries | 50 |
| 🧠 Carbon Conscious | Gold | 50+ entries with CO₂ data | 75 |
| 🦸 Eco Hero | Gold | Track for 30 unique days | 100 |
| 🌍 Planet Protector | Platinum | Log 100 total entries | 200 |
| 👑 Eco Legend | Platinum | 200 entries + 60 unique days | 300 |

Badges are **automatically evaluated** each time you visit the Dashboard or Badges page. Newly earned badges appear as notifications.

### 9.2 Challenges

Challenges are time-limited goals set by administrators:

1. Navigate to **Challenges** page
2. Browse available challenges (each shows target, reward points, and deadline)
3. Click **"Join Challenge 🎯"** to participate
4. Track your progress on the **"My Challenges"** section
5. Progress bar shows completion percentage

### 9.3 Leaderboard

The Leaderboard ranks all users by **Eco Points**:

- 🥇🥈🥉 **Top 3** are displayed on a podium
- Full table shows: Rank, User, Points, Badges, Entries, Total CO₂
- **Your row** is highlighted with a green background and "You" badge
- Share your achievements on Twitter, Facebook, or LinkedIn

---

## 10. Reports & PDF Export

### Viewing Reports

1. Navigate to **Reports** from the main menu
2. The page shows:
   - **Month-over-Month comparison** (current vs. previous month with % change)
   - **Monthly CO₂ Trends** line chart (last 6 months)
   - **Monthly Breakdown** table (Travel, Food, Energy totals by month)
   - **Category Comparison** stacked bar chart

### Exporting to PDF

1. Click the **"Export PDF"** button (top-right of Reports page)
2. A PDF report will download containing:
   - User information and report period
   - CO₂ summary (total, travel, food, energy)
   - Detailed entry tables for the current month
3. The PDF is named: `eco_report_YYYY_MM.pdf`

---

## 11. Profile Management

### Viewing & Editing Your Profile

1. Click your **avatar/name** in the top-right corner → **Profile**
2. The page shows:
   - **Profile card**: Avatar, name, username, eco goal, streak, location, join date
   - **Edit form**: Update your details

### Editable Fields

| Field | Description |
|-------|-------------|
| **First Name / Last Name** | Your display name |
| **Email** | Your email address |
| **Bio** | Short description of your eco journey |
| **Age** | Your age |
| **Location** | City, Country |
| **Eco Goal** | Choose from: Reduce Travel Emissions, Eat More Plant-Based, Save Energy at Home, Achieve Zero Waste, All-Around Eco Warrior |
| **Avatar** | Upload a profile picture (JPEG, PNG) |

### Password Reset

1. Go to the Login page
2. Click **"Forgot your password?"**
3. Enter your email address
4. Check your email (or terminal console in development) for the reset link
5. Click the link and set a new password

---

## 12. Admin Panel

Administrators can manage all data through Django's built-in admin:

1. Navigate to **http://127.0.0.1:8000/admin/**
2. Log in with your **superuser** credentials
3. Available models:

| Section | What You Can Manage |
|---------|-------------------|
| **Accounts** | User Profiles |
| **Tracker** | Travel Entries, Food Entries, Energy Entries |
| **Gamification** | Badges, User Badges, Challenges, User Challenges |
| **Auth** | Users, Groups |

### Common Admin Tasks

- **Add new challenges**: Gamification → Challenges → Add Challenge
- **View all user entries**: Tracker → Travel/Food/Energy Entries
- **Award manual badges**: Gamification → User Badges → Add
- **Manage users**: Auth → Users

---

## 13. Troubleshooting & FAQ

### Common Issues

<details>
<summary><strong>❓ "TemplateSyntaxError: Invalid block tag 'static'"</strong></summary>

**Cause**: A template is missing `{% load static %}` at the top.  
**Fix**: Ensure every template that uses `{% static '...' %}` has `{% load static %}` after `{% extends %}`.

</details>

<details>
<summary><strong>❓ "No module named 'django'" when running manage.py</strong></summary>

**Cause**: Virtual environment is not activated.  
**Fix**: Activate your virtual environment first:
```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

</details>

<details>
<summary><strong>❓ Charts are empty on the Dashboard</strong></summary>

**Cause**: No data has been logged yet.  
**Fix**: Log some entries in the Travel, Food, or Energy trackers. Charts will populate with your data.

</details>

<details>
<summary><strong>❓ Password reset email not received</strong></summary>

**Cause**: The app uses console email backend in development.  
**Fix**: Check your terminal/console output where `runserver` is running. The email content (with the reset link) is printed there.

</details>

<details>
<summary><strong>❓ "Address already in use" when starting server</strong></summary>

**Cause**: Another process is using port 8000.  
**Fix**: Use a different port:
```bash
python manage.py runserver 8080
```

</details>

<details>
<summary><strong>❓ Badges are not being awarded</strong></summary>

**Cause**: Badge evaluation happens when you visit the Dashboard or Badges page.  
**Fix**: Navigate to the Dashboard or Badges page after logging entries. Also ensure seed data was loaded:
```bash
python manage.py seed_data
```

</details>

### FAQ

**Q: Is my data stored securely?**  
A: Data is stored in a local SQLite database. For production deployment, switch to PostgreSQL and configure proper security settings (HTTPS, secure SECRET_KEY, DEBUG=False).

**Q: Can I use this in production?**  
A: This is a development setup. For production, you would need to:
- Set `DEBUG = False` in settings.py
- Generate a secure `SECRET_KEY`
- Configure a production database (PostgreSQL recommended)
- Set up a proper web server (Gunicorn + Nginx)
- Configure HTTPS

**Q: How are CO₂ values calculated?**  
A: CO₂ emissions are calculated using standard emission factors:
- Travel: kg CO₂ per kilometer (varies by transport mode)
- Food: kg CO₂ per serving (varies by food category)
- Energy: kg CO₂ per unit of consumption (kWh, m³, liters)

**Q: Can I export my data?**  
A: Yes! Go to Reports → click "Export PDF" to download a monthly report. Admin users can also access all data through the admin panel.

**Q: How do I add more badges or challenges?**  
A: Log in to the admin panel (http://127.0.0.1:8000/admin/) and add them through the Gamification section.

---

<div align="center">

**🌍 EcoTracker** — Making the world greener, one step at a time. 🌱

</div>

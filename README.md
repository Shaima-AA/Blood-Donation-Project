# Project Name
LifeDrop
## Overview

This repository contains the Python, Django and Postgres backend for **LifeDrop**.

## Technologies Used
- Python
- Django
- HTML
- CSS
- Git & GitHub
- VS Code


## Features

- User registration
- User login and logout
- Authentication middleware
- CRUD API endpoints
## Features


- Two roles: hospitals and donors
- Hospitals post blood announcements with urgency and accepted blood types
- Hospitals edit and delete their own announcements (full CRUD)
- Announcements grouped by urgency: Critical, Urgent and Normal
- Donors browse announcements and apply to donate
- Donors view and cancel their requests
- Hospitals approve, reject or complete donation requests
- Hospital accounts created by the admin in the Django admin panel



## Getting Started

### Prerequisites

Install:

- python
- postgres

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Shaima-AA/Blood-Donation-Project
cd BACKEND_REPOSITORY_NAME
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the environment file

Create `.env` in the root directory:

```env
DB_NAME=your-database-name
DB_PASSWORD=your-database-password
```


### 4. Start the development server

```bash
python manage.py runserver
```



## Data Model

### User

| Field      | Type    | Rules                                  |
| ---------- | ------- | -------------------------------------- |
| `username` | String  | Required, unique                       |
| `password` | String  | Required, hashed                       |
| `is_staff` | Boolean | `True` for hospitals, `False` for donors |

### Announcement

| Field         | Type    | Rules                                              |
| ------------- | ------- | -------------------------------------------------- |
| `title`       | String  | Required, max 150 characters                       |
| `description` | String  | Required                                           |
| `blood_type`  | String  | Required, accepted types stored as a comma list    |
| `urgency`     | String  | `normal`, `urgent` or `critical` (default `normal`) |
| `date`        | Date    | Required, the donation date                        |
| `is_open`     | Boolean | Default `True`                                     |
| `created_by`  | User    | Required, the hospital that posted it              |

### DonationRequest

| Field            | Type         | Rules                                                          |
| ---------------- | ------------ | -------------------------------------------------------------- |
| `announcement`   | Announcement | Required                                                       |
| `donor`          | User         | Required                                                       |
| `blood_type`     | String       | Required, the donor's blood type                               |
| `contact_number` | String       | Required, max 20 characters                                    |
| `status`         | String       | `pending`, `approved`, `rejected` or `completed` (default `pending`) |






## User Stories

**Donor**
1. As a visitor, I want to see all open announcements on the home page, so that I can understand the blood needs before signing up.
2. As a visitor, I want to sign up for an account, so that I can apply to donate.
3. As a donor, I want to log in and log out, so that my account stays secure.
4. As a donor, I want to be taken to the All Announcements page after login, so that I can start browsing right away.
5. As a donor, I want announcements grouped by urgency (Critical, Urgent, Normal), so that I can help the most urgent cases first.
6. As a donor, I want to view the details of an announcement, so that I can see the blood types, date and hospital before applying.
7. As a donor, I want to apply to donate with my blood type and phone number, so that the hospital can contact me.
8. As a donor, I want to be stopped from applying twice to the same announcement, so that I don't create duplicate requests.
9. As a donor, I want to see my requests and their status (pending, approved, rejected, completed), so that I know what happened with each one.
10. As a donor, I want to edit or cancel my pending request, so that I can fix mistakes or change my mind.

**Hospital**

11. As a hospital, I want to log in and land on My Announcements, so that I can manage my posts quickly.
12. As a hospital, I want to post an announcement with a title, description, urgency, donation date and accepted blood types, so that donors know what we need.
13. As a hospital, I want to edit or delete my own announcements, so that the information stays accurate.
14. As a hospital, I want to see all donation requests for my announcements, so that I can decide who to accept.
15. As a hospital, I want to approve, reject or mark a request as completed, so that donors get a clear status and I can track donations.


## Entity Relationships
![alt text](ERD.drawio.png)
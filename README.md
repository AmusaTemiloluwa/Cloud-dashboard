# Cloud Dashboard

A Flask-based web application for managing and monitoring cloud resources.

## Project Description

Cloud Dashboard is a web application that allows users to manage cloud resources through a simple dashboard.

Users can:

- Add cloud resources
- View cloud resources
- Edit cloud resources
- Delete cloud resources
- Search for resources
- View resource statistics
- Store resources permanently using SQLite

## Features

### Resource Management

The dashboard supports:

- EC2
- S3
- RDS

Each resource contains:

- Name
- Type
- Region
- Status

### Dashboard Statistics

The dashboard displays:

- Total Resources
- Running Resources
- Stopped Resources
- Active Resources

### Search

Users can search for resources by:

- Name
- Type
- Region
- Status

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja2

## Project Structure

```text
Cloud Dashboard/
│
├── app.py
├── database.db
├── requirements.txt
├── README.md
├── .gitignore
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── add_resource.html
│   └── edit_resource.html
│
└── venv/

## Dashboard Screenshots

### Dashboard Overview

![Dashboard Overview](screenshot/dashboard-top.png.png)

### Resource Summary

![Resource Summary](screenshot/dashboard-summary.png.png)

### Search and Filters

![Search and Filters](screenshot/dashboard-filters-png.png)
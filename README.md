<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:064E3B,50:059669,100:34D399&height=220&section=header&text=GreenTech%20Logistics&fontSize=44&fontColor=FFFFFF&animation=fadeIn&fontAlignY=38&desc=Shipment%20Order%20Management%20System&descAlignY=58&descSize=18" width="100%" />

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-059669?style=for-the-badge&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logoColor=white)

![Version](https://img.shields.io/badge/Version-2.0.0-success?style=flat-square)
![Tests](https://img.shields.io/badge/Tests-2%20Passed-brightgreen?style=flat-square)
![Project](https://img.shields.io/badge/Project-HND%20Academic-blue?style=flat-square)
![GitHub Downloads](https://img.shields.io/github/downloads/farshadfazeen/greentech-logistics-system/total?style=flat-square&color=059669)
![Website](https://img.shields.io/badge/Website-Netlify-00C7B7?style=flat-square&logo=netlify&logoColor=white)

A Python-based desktop application for managing shipment orders using data structures, algorithms and persistent local database storage.

<a href="https://greentech-logistics-system.netlify.app/">
  <img src="https://img.shields.io/badge/Visit-Official%20Website-059669?style=for-the-badge&logo=netlify&logoColor=white" alt="Official Website" />
</a>

<a href="https://github.com/farshadfazeen/greentech-logistics-system/releases/latest/download/GreenTech-Windows.zip">
  <img src="https://img.shields.io/badge/Download-Windows%20Application-047857?style=for-the-badge&logo=github&logoColor=white" alt="Download Windows Application" />
</a>

<a href="https://github.com/farshadfazeen/greentech-logistics-system/releases/latest">
  <img src="https://img.shields.io/badge/View-Latest%20Release-24292F?style=for-the-badge&logo=github&logoColor=white" alt="Latest Release" />
</a>

</div>

---

## Official Website

<div align="center">

<a href="https://greentech-logistics-system.netlify.app/">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=0:064E3B,50:047857,100:059669&height=150&text=GreenTech%20Logistics&fontSize=32&fontColor=FFFFFF&fontAlignY=38&desc=Explore%20the%20application%20%7C%20Download%20for%20Windows&descSize=16&descAlignY=68" width="100%" alt="GreenTech Logistics Official Website" />
</a>

**[Explore GreenTech Logistics →](https://greentech-logistics-system.netlify.app/)**

Discover the application, explore its features and download the Windows desktop edition directly from the official product website.

[![Visit Website](https://img.shields.io/badge/greentech--logistics--system.netlify.app-064E3B?style=for-the-badge&logo=netlify&logoColor=white)](https://greentech-logistics-system.netlify.app/)

</div>

---

## Overview

GreenTech Logistics is a shipment order management system originally developed for **Unit 19: Data Structures & Algorithms** as part of a Higher National Diploma in Computing.

The original console-based application demonstrates practical implementations of stacks, queues, recursion, linear search and priority-based shipment processing.

Version 2.0 introduces a modern desktop interface, SQLite database integration and a distributable Windows application.

The original academic source code remains preserved within this repository.

## Key Features

| Feature | Description |
|---|---|
| Dashboard | Overview of shipment statistics and order status |
| Urgent Orders | Priority management using LIFO processing |
| Standard Orders | Sequential management using FIFO processing |
| Order Search | Shipment lookup using linear search |
| Fast-Track Delivery | Recursive shipment processing |
| Route Optimisation | Route selection based on delivery time and distance |
| Dispatch History | Records of completed shipment operations |
| Data Persistence | Local SQLite database storage |
| Input Validation | Duplicate order prevention and error handling |
| Desktop Interface | Graphical interface built with CustomTkinter |
| Product Website | Responsive website with direct application downloads |
| Windows Distribution | Standalone executable with bundled dependencies |

## Technology Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,sqlite,html,css,git,github,netlify,vscode&theme=dark" />

</div>

| Technology | Purpose |
|---|---|
| Python | Application logic and development |
| CustomTkinter | Graphical user interface |
| SQLite | Persistent database storage |
| PyInstaller | Windows executable packaging |
| unittest | Automated testing |
| HTML5 | Product website structure |
| CSS3 | Responsive website design |
| Netlify | Product website hosting |
| Git & GitHub | Version control and distribution |
| GitHub Releases | Windows application distribution |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[CustomTkinter Desktop UI]
    B --> C[Python Business Logic]
    C --> D[Shipment Algorithms]
    C --> E[SQLite Database Layer]
    E --> F[(Local SQLite Database)]

    D --> G[Stack / LIFO]
    D --> H[Queue / FIFO]
    D --> I[Linear Search]
    D --> J[Recursion]
    D --> K[Route Selection]

    style A fill:#064E3B,color:#fff,stroke:#059669
    style B fill:#059669,color:#fff,stroke:#047857
    style C fill:#047857,color:#fff,stroke:#065F46
    style F fill:#065F46,color:#fff,stroke:#059669
```

The application operates entirely on the local computer without requiring a separate web server, REST API or cloud database.

## Distribution Architecture

```mermaid
flowchart LR
    A[Product Website] --> B[GitHub Releases]
    B --> C[Windows Application ZIP]
    C --> D[GreenTech.exe]
    D --> E[(Local SQLite Database)]

    style A fill:#064E3B,color:#fff,stroke:#059669
    style B fill:#047857,color:#fff,stroke:#059669
    style D fill:#059669,color:#fff,stroke:#047857
    style E fill:#065F46,color:#fff,stroke:#059669
```

The product website is hosted on Netlify, while downloadable application packages are distributed through GitHub Releases.

The desktop application runs independently after downloading and extracting the Windows package.

## Data Structures & Algorithms

| Concept | Application |
|---|---|
| Stack | Urgent shipment management |
| Queue | Standard shipment management |
| LIFO | Most recently added urgent order processed first |
| FIFO | Earliest standard order processed first |
| Linear Search | Finding shipment records |
| Recursion | Fast-track delivery stages |
| Conditional Logic | Priority handling and route selection |

### Shipment Processing

```mermaid
flowchart LR
    A[New Shipment] --> B{Order Type}
    B -->|Urgent| C[LIFO Processing]
    B -->|Standard| D[FIFO Processing]
    C --> E[Fast-Track Processing]
    E --> F[Ready for Dispatch]
    D --> F
    F --> G[Route Selection]
    G --> H[Dispatch Completed]
```

### Route Optimisation

The system compares predefined routes based on distance and estimated delivery time.

| Route | Distance | Delivery Time |
|---|---:|---:|
| Route A | 12 km | 25 minutes |
| Route B | 8 km | 35 minutes |
| Route C | 15 km | 20 minutes |

- Urgent shipments prioritise the fastest delivery time.
- Standard shipments prioritise the shortest distance.

Route information is simulated for academic demonstration purposes.

## Database

The desktop edition uses SQLite for persistent shipment storage.

The database is automatically created on the user's computer when the application is launched.

```text
~/GreenTech Logistics/greentech.db
```

The database stores shipment identifiers, order names, shipment types, processing status, selected routes and timestamps.

Each installation maintains its own independent local database. No cloud database or external database server is required.

## Project Structure

```text
greentech-logistics-system/
│
├── greentech_logistics_system/
│   └── greentech_logistics_system.py
│
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── logic.py
│   └── ui.py
│
├── tests/
│   └── test_logic.py
│
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

| Component | Responsibility |
|---|---|
| Original HND folder | Preserved console-based academic application |
| `main.py` | Desktop application entry point |
| `src/ui.py` | Graphical interface |
| `src/logic.py` | Shipment operations and algorithms |
| `src/database.py` | SQLite database operations |
| `tests/test_logic.py` | Automated application logic tests |

## Download & Installation

### Option 1 — Windows Application

No separate Python installation is required.

<div align="center">

[![Download GreenTech](https://img.shields.io/badge/Download-GreenTech%20v2.0.0-059669?style=for-the-badge&logo=github&logoColor=white)](https://github.com/farshadfazeen/greentech-logistics-system/releases/latest/download/GreenTech-Windows.zip)

[![Official Website](https://img.shields.io/badge/Official-Product%20Website-064E3B?style=for-the-badge&logo=netlify&logoColor=white)](https://greentech-logistics-system.netlify.app/)

</div>

1. Download the Windows application from the [official website](https://greentech-logistics-system.netlify.app/) or [GitHub Releases](https://github.com/farshadfazeen/greentech-logistics-system/releases/latest).
2. Extract `GreenTech-Windows.zip`.
3. Open the extracted `GreenTech` folder.
4. Launch `GreenTech.exe`.

Keep the executable and its supporting `_internal` folder together.

### System Requirements

| Requirement | Details |
|---|---|
| Operating System | Windows |
| Python Installation | Not required for the packaged application |
| Database Server | Not required |
| Internet Connection | Required for downloading the application |
| Data Storage | Local SQLite database |

### Option 2 — Run from Source

Clone the repository:

```bash
git clone https://github.com/farshadfazeen/greentech-logistics-system.git
cd greentech-logistics-system
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the desktop application:

```bash
python main.py
```

### Run the Original Console Application

```bash
python greentech_logistics_system/greentech_logistics_system.py
```

## Demo Credentials

| Field | Value |
|---|---|
| Username | `admin` |
| Password | `123` |

These credentials are intended for demonstration purposes only.

## Testing

Automated tests cover duplicate order validation and the shipment processing workflow.

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

Verified test results:

```text
test_duplicate ... ok
test_workflow  ... ok

Ran 2 tests
OK
```

## Deployment & Distribution

| Component | Platform | Status |
|---|---|---|
| Desktop Application | Windows | Available |
| Source Code | GitHub | Published |
| Application Package | GitHub Releases | Available |
| Product Website | Netlify | Deployed |
| Database | Local SQLite | Embedded |

### Project Links

| Resource | Link |
|---|---|
| Official Website | [GreenTech Logistics](https://greentech-logistics-system.netlify.app/) |
| Source Code | [GitHub Repository](https://github.com/farshadfazeen/greentech-logistics-system) |
| Latest Release | [GitHub Releases](https://github.com/farshadfazeen/greentech-logistics-system/releases/latest) |
| Windows Application | [Direct Download](https://github.com/farshadfazeen/greentech-logistics-system/releases/latest/download/GreenTech-Windows.zip) |

## Version History

| Version | Description |
|---|---|
| v1.0 | Original Python console-based HND assignment |
| v2.0.0 | Desktop interface, SQLite persistence, automated tests and Windows distribution |

## Academic Context

**Qualification:** Higher National Diploma in Computing

**Unit:** Unit 19 — Data Structures & Algorithms

**Project:** GreenTech Logistics Shipment Order Management System

## Limitations

- Route optimisation uses predefined, simulated route information.
- Authentication uses demonstration credentials.
- Application data is stored locally rather than synchronised across devices.
- The packaged desktop application is intended for Windows.
- The product website provides application information and downloads rather than browser-based shipment management.

---

<div align="center">

### M Farshad

Software Development Portfolio

[![GitHub](https://img.shields.io/badge/GitHub-farshadfazeen-181717?style=for-the-badge&logo=github)](https://github.com/farshadfazeen)

[![Website](https://img.shields.io/badge/GreenTech-Official%20Website-059669?style=for-the-badge&logo=netlify&logoColor=white)](https://greentech-logistics-system.netlify.app/)

**GreenTech Logistics System**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:064E3B,50:059669,100:34D399&height=100&section=footer" width="100%" />

</div>

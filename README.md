# Web Automation Tool

A Python-based web automation tool built with Selenium for automated data collection and processing. This project demonstrates advanced web scraping techniques, scheduled automation, and robust error handling.

## How It Works

```mermaid
flowchart TD
    A[Start Application] --> B[Initialize Chrome Browser]
    B --> C{User Command?}
    
    C -->|start chrome| D[Launch Incognito Chrome]
    C -->|start toggle| E[Begin Data Collection]
    C -->|start schedule| F[Run Scheduled Automation]
    C -->|login| G[Authenticate User]
    C -->|exit| H[End Application]
    
    D --> I[Navigate to Target Website]
    I --> J[Wait for Page Load]
    
    E --> K[Refresh Page]
    K --> L[Extract Table Data]
    L --> M{Data Found?}
    
    M -->|No| N[Wait & Retry]
    N --> K
    
    M -->|Yes| O[Filter Leads by Criteria]
    O --> P{Lead Qualifies?}
    
    P -->|No| Q[Log Rejection]
    Q --> R{More Leads?}
    
    P -->|Yes| S[Select Lead Checkbox]
    S --> T{Test Mode?}
    
    T -->|Yes| U[Log Selection]
    T -->|No| V[Click Submit Button]
    
    U --> W[Accept Alert]
    V --> W
    W --> X[Close & Reopen Window]
    X --> Y[Add to Lead Count]
    Y --> Z{Break After First?}
    
    Z -->|Yes| AA[End Session]
    Z -->|No| R
    
    R -->|Yes| K
    R -->|No| AA
    
    F --> BB[Calculate Next Runtime]
    BB --> CC{Time to Run?}
    
    CC -->|No| DD[Sleep Until Next Run]
    DD --> BB
    
    CC -->|Yes| E
    
    G --> EE[Enter Credentials]
    EE --> FF[Handle Security Questions]
    FF --> GG[Navigate to Leads Section]
    GG --> I
    
    AA --> H
    
    style A fill:#e1f5fe
    style H fill:#ffebee
    style E fill:#f3e5f5
    style F fill:#f3e5f5
    style O fill:#e8f5e8
    style S fill:#fff3e0
    style AA fill:#fce4ec
```

## Features

- **Scheduled Automation**: Run automated tasks at specific times throughout the day
- **Web Scraping**: Extract and process data from web tables and forms
- **Intelligent Filtering**: Apply business logic to filter and qualify leads/data
- **Error Handling**: Robust exception handling and logging
- **Configurable Parameters**: Easily adjustable settings for different use cases
- **Headless Browser Support**: Chrome automation with incognito mode

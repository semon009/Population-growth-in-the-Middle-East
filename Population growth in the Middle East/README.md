# 🌍 Population growth in the Middle East Visualization

An interactive animated visualization showing population growth across 16 Middle Eastern countries from 2000 to 2025.

![Population growth Demo](https://img.shields.io/badge/Status-Active-success)
![Python](https://img.shields.io/badge/Python-3.7+-blue)
![Flask](https://img.shields.io/badge/Flask-2.0+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Countries Included](#countries-included)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Technologies Used](#technologies-used)
- [Customization](#customization)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This project creates a dynamic, animated bar chart race that visualizes population changes in Middle Eastern countries over a 25-year period (2000-2025). The visualization smoothly animates the population growth, automatically reordering countries based on their population size at each point in time.

## ✨ Features

### Core Features
- 📊 **Real-time Animation**: Smooth transitions showing population changes over 25 years
- 🏆 **Dynamic Ranking**: Countries automatically reorder based on population
- 🎨 **Beautiful UI**: Modern, glassmorphic design with smooth animations
- 🌓 **Dark/Light Mode**: Toggle between dark and light themes
- 📱 **Responsive Design**: Works on desktop, tablet, and mobile devices

### Interactive Controls
- ▶️ **Play/Pause**: Control the animation playback
- 🔄 **Reset**: Return to the starting year (2000)
- 🎚️ **Timeline Slider**: Manually scrub through any year
- ⚡ **Speed Control**: Choose from 4 animation speeds (Slow, Normal, Fast, Very Fast)

### Data Visualization
- 📈 **Linear Interpolation**: Smooth data transitions between years
- 🎨 **Color-coded Countries**: Each country has a unique color for easy tracking
- 📊 **Proportional Bars**: Bar widths represent relative population sizes
- 🔢 **Real-time Values**: Display current population in millions

## 🗺️ Countries Included

The visualization includes 16 Middle Eastern countries:

| Country | 2000 Population | 2025 Population | Growth Rate |
|---------|----------------|-----------------|-------------|
| 🇪🇬 Egypt | 67.3M | 112.7M | +67.5% |
| 🇹🇷 Turkey | 64.3M | 85.8M | +33.4% |
| 🇮🇷 Iran | 65.6M | 89.2M | +36.0% |
| 🇮🇶 Iraq | 24.5M | 45.5M | +85.7% |
| 🇸🇦 Saudi Arabia | 20.8M | 36.9M | +77.4% |
| 🇾🇪 Yemen | 17.9M | 34.4M | +92.2% |
| 🇸🇾 Syria | 16.4M | 23.2M | +41.5% |
| 🇦🇪 UAE | 3.1M | 9.5M | +206.5% |
| 🇯🇴 Jordan | 4.8M | 11.3M | +135.4% |
| 🇵🇸 Palestine | 3.2M | 5.5M | +71.9% |
| 🇮🇱 Israel | 6.1M | 9.7M | +59.0% |
| 🇱🇧 Lebanon | 3.5M | 5.5M | +57.1% |
| 🇴🇲 Oman | 2.4M | 4.7M | +95.8% |
| 🇰🇼 Kuwait | 2.0M | 4.3M | +115.0% |
| 🇶🇦 Qatar | 0.6M | 2.7M | +350.0% |
| 🇧🇭 Bahrain | 0.7M | 1.5M | +114.3% |

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Step-by-Step Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/Population growth in the Middle East.git
cd Population growth in the Middle East
```

2. **Create a virtual environment** (recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install flask
```

4. **Run the application**
```bash
python app.py
```

5. **Open your browser**
Navigate to: `http://localhost:5000`

## 💻 Usage

### Basic Controls

1. **Play/Pause Button**: Click to start or pause the animation
2. **Reset Button**: Return to year 2000
3. **Theme Toggle**: Switch between dark and light modes
4. **Timeline Slider**: Drag to any year between 2000-2025
5. **Speed Selector**: Choose animation speed from dropdown

### Keyboard Shortcuts

- `Space`: Play/Pause (when focused on play button)
- `R`: Reset (when focused on reset button)

### Best Practices

- Start in **Dark Mode** for optimal contrast
- Use **Normal Speed** for first viewing
- Try **Slow Speed** to observe detailed changes
- Use **Timeline Slider** to compare specific years

## 📁 Project Structure

```
Population growth in the Middle East/
│
├── app.py                    # Main Flask application
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── LICENSE                   # MIT License
│
└── screenshots/              # Screenshots (optional)
    ├── demo-dark.png
    └── demo-light.png
```

### File Descriptions

- **app.py**: Contains all the backend logic, data, and HTML template
- **README.md**: Complete documentation
- **requirements.txt**: List of Python packages needed
- **LICENSE**: Open source license information

## 🔧 How It Works

### 1. Data Structure

```python
countries_data = {
    "Egypt": {
        "pop_2000": 67.3,    # Population in millions (year 2000)
        "pop_2025": 112.7,   # Population in millions (year 2025)
        "color": "#FF6B6B"   # Unique color for visualization
    },
    # ... more countries
}
```

### 2. Historical Data Calculation

The `calculate_historical_data()` function:
- Creates 26 data points (one per year from 2000-2025)
- Uses linear interpolation between start and end values
- Calculates growth percentages for each country

```python
# Linear interpolation formula
population = pop_2000 + ((pop_2025 - pop_2000) * progress)
# where progress = (current_year - 2000) / 25
```

### 3. Animation System

**Animation Loop:**
1. Increment current year by small amount (0.05)
2. Get interpolated population for each country
3. Sort countries by population
4. Update bar widths and positions
5. Repeat until year 2025

**Smooth Transitions:**
- CSS `transition` property for smooth bar movements
- 800ms cubic-bezier easing for natural motion
- Position updates trigger automatic reordering

### 4. Frontend Architecture

**HTML Structure:**
```
Container
├── Header (Title, Subtitle, Date)
├── Chart Container
│   ├── Chart Header (Title, Legend)
│   └── Bars Container (Dynamic country bars)
└── Controls
    ├── Playback Controls (Play, Reset, Theme)
    ├── Timeline (Year slider)
    └── Speed Control (Dropdown selector)
```

**JavaScript Components:**
- `initChart()`: Creates DOM elements
- `updateChart()`: Updates visualization
- `animate()`: Animation loop
- `getPopulationAtYear()`: Data interpolation
- Event listeners: User interaction handlers

### 5. Styling System

**CSS Variables:**
- Theme colors in `:root` and `.light-mode`
- Easy theme switching
- Consistent design system

**Key Techniques:**
- Glassmorphism (backdrop-filter, transparency)
- Gradient backgrounds
- Shadow layers for depth
- Responsive flexbox layouts

## 🛠️ Technologies Used

### Backend
- **Flask 2.0+**: Python web framework
- **Python 3.7+**: Programming language

### Frontend
- **HTML5**: Structure
- **CSS3**: Styling (Custom properties, Flexbox, Animations)
- **Vanilla JavaScript**: Interactivity (No frameworks needed)

### Design
- **Google Fonts**: Inter font family
- **CSS Variables**: Theming system
- **Linear Gradients**: Visual effects

## 🎨 Customization

### Adding New Countries

1. Add data to `countries_data` dictionary:
```python
"New Country": {
    "pop_2000": 10.5,
    "pop_2025": 15.8,
    "color": "#NEW_COLOR"
}
```

2. Choose a unique hex color from [Color Hunt](https://colorhunt.co/)

### Changing Time Period

1. Modify year range in `calculate_historical_data()`:
```python
years_total = 30  # Change from 25 to 30 for 2000-2030
```

2. Update HTML slider:
```html
<input type="range" id="yearSlider" min="2000" max="2030" value="2000">
```

3. Update year labels in HTML

### Styling Modifications

**Change Primary Color:**
```css
:root {
    --accent-primary: #your-color-here;
}
```

**Adjust Animation Speed:**
```javascript
let updateInterval = 20;  // Lower = faster (milliseconds)
let yearIncrement = 0.1;  // Higher = bigger jumps
```

**Modify Bar Heights:**
```css
.bar-wrapper {
    height: 60px;  /* Change from 48px */
}
```

### Data Sources

You can replace population data with any metric:
- GDP growth
- CO2 emissions
- Internet penetration
- Literacy rates
- Any time-series data

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Commit your changes**
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/AmazingFeature
   ```
5. **Open a Pull Request**

### Ideas for Contributions

- [ ] Add more countries or regions
- [ ] Export visualization as video/GIF
- [ ] Add data source citations
- [ ] Implement data upload feature
- [ ] Add comparison mode (multiple regions)
- [ ] Create API endpoints for data
- [ ] Add unit tests
- [ ] Improve mobile responsiveness
- [ ] Add accessibility features (ARIA labels)
- [ ] Create Docker container

## 📊 Data Sources

Population data is based on estimates from:
- United Nations Population Division
- World Bank Open Data
- National statistical agencies

**Note:** Data is approximate and for visualization purposes.

## 🐛 Known Issues

- Very fast animation speed may cause visual glitches on slow devices
- Bar labels may overlap on very small screens (< 320px width)
- Safari may have minor CSS animation differences

## 🔮 Future Enhancements

- [ ] Add per-country detail view
- [ ] Export chart as PNG/SVG
- [ ] Add comparison between two time periods
- [ ] Implement zoom/pan functionality
- [ ] Add sound effects
- [ ] Create mobile app version
- [ ] Add more visualization types (line charts, maps)
- [ ] Real-time data updates
- [ ] Multi-language support

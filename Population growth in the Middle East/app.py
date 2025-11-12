from flask import Flask, render_template_string
import json

app = Flask(__name__)

# Population data in millions for Middle East countries (2000 and 2025)
countries_data = {
    "Egypt": {"pop_2000": 67.3, "pop_2025": 112.7, "color": "#FF6B6B"},
    "Turkey": {"pop_2000": 64.3, "pop_2025": 85.8, "color": "#E74C3C"},
    "Iran": {"pop_2000": 65.6, "pop_2025": 89.2, "color": "#4ECDC4"},
    "Iraq": {"pop_2000": 24.5, "pop_2025": 45.5, "color": "#45B7D1"},
    "Saudi Arabia": {"pop_2000": 20.8, "pop_2025": 36.9, "color": "#27AE60"},
    "Yemen": {"pop_2000": 17.9, "pop_2025": 34.4, "color": "#FFA07A"},
    "Syria": {"pop_2000": 16.4, "pop_2025": 23.2, "color": "#F39C12"},
    "UAE": {"pop_2000": 3.1, "pop_2025": 9.5, "color": "#9B59B6"},
    "Jordan": {"pop_2000": 4.8, "pop_2025": 11.3, "color": "#1ABC9C"},
    "Palestine": {"pop_2000": 3.2, "pop_2025": 5.5, "color": "#34495E"},
    "Israel": {"pop_2000": 6.1, "pop_2025": 9.7, "color": "#3498DB"},
    "Lebanon": {"pop_2000": 3.5, "pop_2025": 5.5, "color": "#E67E22"},
    "Oman": {"pop_2000": 2.4, "pop_2025": 4.7, "color": "#16A085"},
    "Kuwait": {"pop_2000": 2.0, "pop_2025": 4.3, "color": "#D35400"},
    "Qatar": {"pop_2000": 0.6, "pop_2025": 2.7, "color": "#8E44AD"},
    "Bahrain": {"pop_2000": 0.7, "pop_2025": 1.5, "color": "#C0392B"}
}

def calculate_historical_data():
    """
    Calculate complete historical population data from 2000 to 2025
    Creates yearly data points with linear interpolation between start and end values
    """
    years_total = 25  # 2000 to 2025
    
    historical = {}
    
    for country, data in countries_data.items():
        pop_2000 = data["pop_2000"]
        pop_2025 = data["pop_2025"]
        
        # Calculate total growth over the period
        total_growth = pop_2025 - pop_2000
        
        country_history = []
        
        # Generate data points for each year
        for year in range(0, years_total + 1):
            # Linear growth from 2000 to 2025
            progress = year / years_total
            population = pop_2000 + (total_growth * progress)
            
            country_history.append({
                "year": 2000 + year,
                "population": population
            })
        
        # Calculate growth percentage
        growth_percentage = ((pop_2025 - pop_2000) / pop_2000) * 100
        
        historical[country] = {
            "data": country_history,
            "color": data["color"],
            "pop_2000": pop_2000,
            "pop_2025": pop_2025,
            "growth_percentage": growth_percentage
        }
    
    return historical

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Middle East Population Race | 2000-2025</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-primary: #0f172a;
            --bg-secondary: #1e293b;
            --bg-card: rgba(30, 41, 59, 0.8);
            --text-primary: #f1f5f9;
            --text-secondary: #94a3b8;
            --accent-primary: #3b82f6;
            --accent-secondary: #8b5cf6;
            --border-color: rgba(148, 163, 184, 0.1);
            --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
            --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            --shadow-lg: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
            --shadow-xl: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
        }

        body.light-mode {
            --bg-primary: #f8fafc;
            --bg-secondary: #f1f5f9;
            --bg-card: rgba(255, 255, 255, 0.95);
            --text-primary: #0f172a;
            --text-secondary: #475569;
            --accent-primary: #2563eb;
            --accent-secondary: #7c3aed;
            --border-color: rgba(15, 23, 42, 0.08);
            --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
            --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
            --shadow-lg: 0 20px 25px -5px rgba(0, 0, 0, 0.05);
            --shadow-xl: 0 25px 50px -12px rgba(0, 0, 0, 0.15);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            min-height: 100vh;
            padding: 20px;
            transition: background 0.3s ease, color 0.3s ease;
        }

        .container {
            max-width: 1400px;
            margin: 0 auto;
        }

        .header {
            text-align: center;
            margin-bottom: 40px;
            padding: 30px 20px;
            background: var(--bg-card);
            border-radius: 20px;
            border: 1px solid var(--border-color);
            backdrop-filter: blur(10px);
            box-shadow: var(--shadow-lg);
        }

        .header h1 {
            font-size: 2.5em;
            font-weight: 700;
            margin-bottom: 12px;
            background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }

        .header .subtitle {
            font-size: 1.1em;
            color: var(--text-secondary);
            margin-bottom: 20px;
        }

        .date-display {
            font-size: 1.8em;
            font-weight: 700;
            color: var(--accent-primary);
            margin-top: 15px;
            letter-spacing: -0.5px;
        }

        .chart-container {
            background: var(--bg-card);
            border-radius: 20px;
            padding: 40px;
            margin-bottom: 30px;
            backdrop-filter: blur(10px);
            box-shadow: var(--shadow-xl);
            border: 1px solid var(--border-color);
            min-height: 750px;
        }

        .chart-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 2px solid var(--border-color);
        }

        .chart-title {
            font-size: 1.4em;
            font-weight: 600;
            color: var(--text-primary);
        }

        .legend {
            display: flex;
            gap: 20px;
            font-size: 0.9em;
            color: var(--text-secondary);
        }

        .legend-item {
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .legend-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: var(--accent-primary);
        }

        .bars-container {
            position: relative;
            min-height: 650px;
        }

        .country-bar {
            display: flex;
            align-items: center;
            margin-bottom: 15px;
            position: absolute;
            width: calc(100% - 60px);
            transition: top 0.8s cubic-bezier(0.4, 0, 0.2, 1);
        }

        .rank {
            width: 50px;
            font-size: 1.3em;
            font-weight: 700;
            text-align: center;
            color: var(--accent-primary);
        }

        .country-name {
            width: 140px;
            font-weight: 600;
            padding: 0 20px;
            font-size: 1em;
            color: var(--text-primary);
        }

        .bar-wrapper {
            flex: 1;
            height: 48px;
            background: var(--bg-secondary);
            border-radius: 24px;
            overflow: hidden;
            position: relative;
            border: 1px solid var(--border-color);
        }

        .bar {
            height: 100%;
            border-radius: 24px;
            display: flex;
            align-items: center;
            justify-content: flex-end;
            padding-right: 20px;
            font-weight: 700;
            font-size: 0.95em;
            transition: width 0.8s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: inset 0 2px 4px rgba(255, 255, 255, 0.1);
            position: relative;
        }

        .bar::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 50%;
            background: linear-gradient(180deg, rgba(255, 255, 255, 0.2), transparent);
            border-radius: 24px 24px 0 0;
        }

        .bar-label {
            position: relative;
            z-index: 1;
            text-shadow: 0 1px 2px rgba(0, 0, 0, 0.3);
            color: white;
        }

        .pop-value {
            width: 150px;
            text-align: right;
            font-weight: 700;
            padding-left: 20px;
            font-size: 1.05em;
            color: var(--text-primary);
        }

        .controls {
            background: var(--bg-card);
            border-radius: 20px;
            padding: 30px;
            backdrop-filter: blur(10px);
            box-shadow: var(--shadow-lg);
            border: 1px solid var(--border-color);
        }

        .control-section {
            margin-bottom: 25px;
        }

        .control-section:last-child {
            margin-bottom: 0;
        }

        .control-section-title {
            font-size: 0.9em;
            font-weight: 600;
            color: var(--text-secondary);
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 15px;
        }

        .control-buttons {
            display: flex;
            gap: 12px;
            justify-content: center;
            flex-wrap: wrap;
        }

        button {
            padding: 14px 32px;
            font-size: 1em;
            font-weight: 600;
            border: none;
            border-radius: 12px;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: var(--shadow-md);
            font-family: 'Inter', sans-serif;
        }

        button:hover {
            transform: translateY(-2px);
            box-shadow: var(--shadow-lg);
        }

        button:active {
            transform: translateY(0);
        }

        button:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }

        #playPauseBtn {
            background: linear-gradient(135deg, #ef4444, #dc2626);
            color: white;
        }

        #resetBtn {
            background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
            color: white;
        }

        #themeToggle {
            background: var(--bg-secondary);
            color: var(--text-primary);
            border: 2px solid var(--border-color);
        }

        .slider-container {
            margin-top: 8px;
        }

        .year-labels {
            display: flex;
            justify-content: space-between;
            margin-bottom: 12px;
            font-size: 0.85em;
            color: var(--text-secondary);
            font-weight: 600;
        }

        input[type="range"] {
            width: 100%;
            height: 8px;
            border-radius: 4px;
            background: var(--bg-secondary);
            outline: none;
            -webkit-appearance: none;
            border: 1px solid var(--border-color);
        }

        input[type="range"]::-webkit-slider-thumb {
            -webkit-appearance: none;
            appearance: none;
            width: 24px;
            height: 24px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
            cursor: pointer;
            box-shadow: 0 2px 8px rgba(59, 130, 246, 0.4);
            border: 3px solid var(--bg-card);
        }

        input[type="range"]::-moz-range-thumb {
            width: 24px;
            height: 24px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
            cursor: pointer;
            border: 3px solid var(--bg-card);
            box-shadow: 0 2px 8px rgba(59, 130, 246, 0.4);
        }

        .speed-control {
            text-align: center;
        }

        .speed-control label {
            margin-right: 12px;
            font-weight: 600;
            color: var(--text-primary);
        }

        .speed-control select {
            padding: 10px 18px;
            border-radius: 8px;
            border: 2px solid var(--border-color);
            background: var(--bg-secondary);
            color: var(--text-primary);
            font-size: 1em;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.3s ease;
            font-family: 'Inter', sans-serif;
        }

        .speed-control select:hover {
            border-color: var(--accent-primary);
        }

        .speed-control select:focus {
            outline: none;
            border-color: var(--accent-primary);
            box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
        }

        .stats-info {
            text-align: center;
            margin-top: 20px;
            padding-top: 20px;
            border-top: 1px solid var(--border-color);
            font-size: 0.9em;
            color: var(--text-secondary);
        }

        @media (max-width: 768px) {
            .header h1 {
                font-size: 1.8em;
            }

            .chart-container {
                padding: 20px;
            }

            .country-name {
                width: 100px;
                font-size: 0.9em;
            }

            .pop-value {
                width: 120px;
                font-size: 0.95em;
            }

            .control-buttons {
                flex-direction: column;
            }

            button {
                width: 100%;
            }
        }

        .loading {
            opacity: 0;
            animation: fadeIn 0.5s ease forwards;
        }

        @keyframes fadeIn {
            to {
                opacity: 1;
            }
        }
    </style>
</head>
<body>
    <div class="container loading">
        <div class="header">
            <h1>🌍 Middle East Population Race</h1>
            <p class="subtitle">Population Growth Visualization (2000-2025)</p>
            <div class="date-display" id="dateDisplay">Year 2000</div>
        </div>

        <div class="chart-container">
            <div class="chart-header">
                <div class="chart-title">Population Rankings</div>
                <div class="legend">
                    <div class="legend-item">
                        <div class="legend-dot"></div>
                        <span>Population in Millions</span>
                    </div>
                </div>
            </div>
            <div class="bars-container" id="barsContainer">
                <!-- Bars will be generated here dynamically -->
            </div>
        </div>

        <div class="controls">
            <div class="control-section">
                <div class="control-section-title">Playback Controls</div>
                <div class="control-buttons">
                    <button id="playPauseBtn">▶ Play</button>
                    <button id="resetBtn">↺ Reset</button>
                    <button id="themeToggle">☀ Light Mode</button>
                </div>
            </div>

            <div class="control-section">
                <div class="control-section-title">Timeline</div>
                <div class="slider-container">
                    <div class="year-labels">
                        <span>2000</span>
                        <span>2005</span>
                        <span>2010</span>
                        <span>2015</span>
                        <span>2020</span>
                        <span>2025</span>
                    </div>
                    <input type="range" id="yearSlider" min="2000" max="2025" value="2000" step="0.1">
                </div>
            </div>

            <div class="control-section">
                <div class="control-section-title">Animation Speed</div>
                <div class="speed-control">
                    <label for="speedSelect">Speed:</label>
                    <select id="speedSelect">
                        <option value="50">Slow</option>
                        <option value="30" selected>Normal</option>
                        <option value="15">Fast</option>
                        <option value="8">Very Fast</option>
                    </select>
                </div>
            </div>

            <div class="stats-info">
                Data shows population in millions across 16 Middle Eastern countries
            </div>
        </div>
    </div>

    <script>
        const countriesData = {{ countries_data | tojson }};
        let currentYear = 2000;
        let isPlaying = false;
        let animationFrame;
        let updateInterval = 30;
        let yearIncrement = 0.05;
        let countryElements = {};

        const playPauseBtn = document.getElementById('playPauseBtn');
        const resetBtn = document.getElementById('resetBtn');
        const yearSlider = document.getElementById('yearSlider');
        const dateDisplay = document.getElementById('dateDisplay');
        const barsContainer = document.getElementById('barsContainer');
        const themeToggle = document.getElementById('themeToggle');
        const speedSelect = document.getElementById('speedSelect');

        /**
         * Initialize the chart by creating DOM elements for each country
         */
        function initChart() {
            barsContainer.innerHTML = '';
            
            Object.keys(countriesData).forEach((countryName, index) => {
                const countryDiv = document.createElement('div');
                countryDiv.className = 'country-bar';
                countryDiv.innerHTML = `
                    <div class="rank">#${index + 1}</div>
                    <div class="country-name">${countryName}</div>
                    <div class="bar-wrapper">
                        <div class="bar" style="background: ${countriesData[countryName].color};">
                            <span class="bar-label"></span>
                        </div>
                    </div>
                    <div class="pop-value">0M</div>
                `;
                barsContainer.appendChild(countryDiv);
                
                countryElements[countryName] = {
                    element: countryDiv,
                    rank: countryDiv.querySelector('.rank'),
                    bar: countryDiv.querySelector('.bar'),
                    barLabel: countryDiv.querySelector('.bar-label'),
                    popValue: countryDiv.querySelector('.pop-value')
                };
            });
            
            updateChart(currentYear);
        }

        /**
         * Get interpolated population value for a specific year
         * @param {Array} countryData - Array of year/population data points
         * @param {number} year - Target year
         * @returns {number} Interpolated population
         */
        function getPopulationAtYear(countryData, year) {
            for (let i = 0; i < countryData.length - 1; i++) {
                const point1 = countryData[i];
                const point2 = countryData[i + 1];
                
                if (year >= point1.year && year <= point2.year) {
                    const progress = (year - point1.year) / (point2.year - point1.year);
                    return point1.population + (point2.population - point1.population) * progress;
                }
            }
            
            if (year < countryData[0].year) return countryData[0].population;
            return countryData[countryData.length - 1].population;
        }

        /**
         * Update chart visualization for a given year
         * @param {number} year - Year to display
         */
        function updateChart(year) {
            const countryArray = [];
            
            // Get population for each country at this year
            for (const [name, data] of Object.entries(countriesData)) {
                const population = getPopulationAtYear(data.data, year);
                countryArray.push({
                    name: name,
                    population: population,
                    color: data.color
                });
            }

            // Sort by population (descending)
            countryArray.sort((a, b) => b.population - a.population);

            // Find max population for scaling bars
            const maxPop = Math.max(...countryArray.map(c => c.population), 1);

            // Update each country's position and bar width
            countryArray.forEach((country, index) => {
                const countryEl = countryElements[country.name];
                if (!countryEl) return;

                const barWidth = (country.population / maxPop) * 100;
                const topPosition = index * 60; // 60px spacing between bars

                // Update position with smooth transition
                countryEl.element.style.top = `${topPosition}px`;
                
                // Update rank number
                countryEl.rank.textContent = `#${index + 1}`;
                
                // Update bar width
                countryEl.bar.style.width = `${barWidth}%`;
                
                // Update population display
                const displayPop = country.population.toFixed(1);
                countryEl.popValue.textContent = `${displayPop}M`;
                
                // Show/hide label based on bar width
                if (barWidth > 15) {
                    countryEl.barLabel.textContent = `${displayPop}M`;
                } else {
                    countryEl.barLabel.textContent = '';
                }
            });

            // Update year display
            dateDisplay.textContent = `Year ${Math.round(year)}`;
        }

        /**
         * Animation loop function
         */
        function animate() {
            if (!isPlaying) return;
            
            currentYear += yearIncrement;
            
            // Stop at end year
            if (currentYear >= 2025) {
                currentYear = 2025;
                pause();
            }
            
            yearSlider.value = currentYear;
            updateChart(currentYear);
            
            animationFrame = setTimeout(animate, updateInterval);
        }

        /**
         * Start playing the animation
         */
        function play() {
            if (isPlaying) return;
            
            // Reset to start if at the end
            if (currentYear >= 2025) {
                currentYear = 2000;
                yearSlider.value = currentYear;
                updateChart(currentYear);
            }
            
            isPlaying = true;
            playPauseBtn.textContent = '⏸ Pause';
            animate();
        }

        /**
         * Pause the animation
         */
        function pause() {
            isPlaying = false;
            playPauseBtn.textContent = '▶ Play';
            if (animationFrame) {
                clearTimeout(animationFrame);
            }
        }

        /**
         * Reset animation to start
         */
        function reset() {
            pause();
            currentYear = 2000;
            yearSlider.value = currentYear;
            updateChart(currentYear);
        }

        // Event Listeners
        playPauseBtn.addEventListener('click', () => {
            if (isPlaying) {
                pause();
            } else {
                play();
            }
        });

        resetBtn.addEventListener('click', reset);

        yearSlider.addEventListener('input', (e) => {
            pause();
            currentYear = parseFloat(e.target.value);
            updateChart(currentYear);
        });

        themeToggle.addEventListener('click', () => {
            document.body.classList.toggle('light-mode');
            themeToggle.textContent = document.body.classList.contains('light-mode') 
                ? '🌙 Dark Mode' 
                : '☀ Light Mode';
        });

        speedSelect.addEventListener('change', (e) => {
            const speed = parseInt(e.target.value);
            updateInterval = speed;
            yearIncrement = speed / 600;
            
            // Restart animation with new speed if playing
            if (isPlaying) {
                pause();
                play();
            }
        });

        // Initialize chart on page load
        initChart();
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    historical_data = calculate_historical_data()
    return render_template_string(HTML_TEMPLATE, countries_data=historical_data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
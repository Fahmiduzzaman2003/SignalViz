// Signal Visualizer - JavaScript

let currentScheme = null;
let currentData = null;

// Tab Management
function showTab(tabName) {
    // Hide all tab contents
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    
    // Remove active from all buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    
    // Show selected tab
    if (tabName === 'single') {
        document.getElementById('single-mode').classList.add('active');
        document.querySelectorAll('.tab-btn')[0].classList.add('active');
        document.getElementById('compare-results').style.display = 'none';
    } else {
        document.getElementById('compare-mode').classList.add('active');
        document.querySelectorAll('.tab-btn')[1].classList.add('active');
        document.getElementById('results-section').style.display = 'none';
    }
}

// Generate Random Binary Data
async function generateRandom(length) {
    try {
        const response = await fetch('/generate_random', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ length: length })
        });
        
        const result = await response.json();
        
        if (response.ok) {
            document.getElementById('binaryInput').value = result.data;
        } else {
            alert('Error: ' + result.error);
        }
    } catch (error) {
        alert('Error generating random data: ' + error.message);
    }
}

// Clear Input
function clearInput() {
    document.getElementById('binaryInput').value = '';
    currentScheme = null;
    currentData = null;
    document.getElementById('results-section').style.display = 'none';
    document.getElementById('compare-results').style.display = 'none';
    
    // Clear selected scheme
    document.querySelectorAll('.scheme-card').forEach(card => {
        card.classList.remove('selected');
    });
    document.getElementById('selected-scheme').style.display = 'none';
}

// Select Scheme
function selectScheme(scheme) {
    currentScheme = scheme;
    
    // Update UI
    document.querySelectorAll('.scheme-card').forEach(card => {
        card.classList.remove('selected');
    });
    
    event.currentTarget.classList.add('selected');
    
    // Show selected scheme info
    const schemeName = event.currentTarget.querySelector('h3').textContent;
    document.getElementById('selected-scheme-name').textContent = schemeName;
    document.getElementById('selected-scheme').style.display = 'block';
}

// Validate Binary Input
function validateInput() {
    const input = document.getElementById('binaryInput').value.trim();
    
    if (!input) {
        alert('Please enter binary data or generate random data.');
        return null;
    }
    
    if (!/^[01]+$/.test(input)) {
        alert('Input must contain only 0s and 1s.');
        return null;
    }
    
    if (input.length > 32) {
        alert('Maximum 32 bits allowed.');
        return null;
    }
    
    return input;
}

// Visualize Single Scheme
async function visualize() {
    const data = validateInput();
    if (!data) return;
    
    if (!currentScheme) {
        alert('Please select an encoding scheme.');
        return;
    }
    
    currentData = data;
    
    // Show loading
    document.getElementById('loading').style.display = 'flex';
    
    try {
        const response = await fetch('/encode', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                data: data,
                scheme: currentScheme
            })
        });
        
        const result = await response.json();
        
        if (response.ok) {
            // Display plot
            const plotData = JSON.parse(result.plot);
            
            // Add animation configuration
            const config = {
                responsive: true,
                displayModeBar: true,
                displaylogo: false,
                modeBarButtonsToRemove: ['pan2d', 'lasso2d', 'select2d']
            };
            
            // Animate the plot appearance
            Plotly.newPlot('plot-container', plotData.data, plotData.layout, config).then(() => {
                // Add glowing animation to signal trace
                animateSignalGlow();
            });
            
            // Display scheme info
            displaySchemeInfo(result.info);
            
            // Show results section
            document.getElementById('results-section').style.display = 'block';
            document.getElementById('compare-results').style.display = 'none';
            
            // Scroll to results
            document.getElementById('results-section').scrollIntoView({ 
                behavior: 'smooth',
                block: 'start'
            });
        } else {
            alert('Error: ' + result.error);
        }
    } catch (error) {
        alert('Error generating visualization: ' + error.message);
    } finally {
        // Hide loading
        document.getElementById('loading').style.display = 'none';
    }
}

// Display Scheme Information
function displaySchemeInfo(info) {
    const infoDiv = document.getElementById('scheme-info');
    infoDiv.innerHTML = `
        <h3>${info.name}</h3>
        <p><strong>Description:</strong> ${info.description}</p>
        <p><strong>Advantages:</strong> ${info.pros}</p>
        <p><strong>Disadvantages:</strong> ${info.cons}</p>
    `;
}

// Compare Multiple Schemes
async function compareSchemes() {
    const data = validateInput();
    if (!data) return;
    
    // Get selected schemes
    const checkboxes = document.querySelectorAll('input[name="compare-scheme"]:checked');
    const schemes = Array.from(checkboxes).map(cb => cb.value);
    
    if (schemes.length < 2) {
        alert('Please select at least 2 schemes to compare.');
        return;
    }
    
    if (schemes.length > 4) {
        alert('Maximum 4 schemes can be compared at once.');
        return;
    }
    
    currentData = data;
    
    // Show loading
    document.getElementById('loading').style.display = 'flex';
    
    try {
        const response = await fetch('/compare', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                data: data,
                schemes: schemes
            })
        });
        
        const result = await response.json();
        
        if (response.ok) {
            displayCompareResults(result.plots);
            
            // Show compare results section
            document.getElementById('compare-results').style.display = 'block';
            document.getElementById('results-section').style.display = 'none';
            
            // Scroll to results
            document.getElementById('compare-results').scrollIntoView({ 
                behavior: 'smooth',
                block: 'start'
            });
        } else {
            alert('Error: ' + result.error);
        }
    } catch (error) {
        alert('Error comparing schemes: ' + error.message);
    } finally {
        // Hide loading
        document.getElementById('loading').style.display = 'none';
    }
}

// Display Comparison Results
function displayCompareResults(plots) {
    const container = document.getElementById('compare-results');
    container.innerHTML = '<h2 class="text-center" style="color: var(--primary-color); margin-bottom: 20px;">Scheme Comparison</h2>';
    
    plots.forEach((item, index) => {
        const plotDiv = document.createElement('div');
        plotDiv.className = 'compare-item';
        plotDiv.innerHTML = `
            <div id="compare-plot-${index}"></div>
            <div class="scheme-info">
                <h3>${item.info.name}</h3>
                <p><strong>Description:</strong> ${item.info.description}</p>
                <p><strong>Advantages:</strong> ${item.info.pros}</p>
                <p><strong>Disadvantages:</strong> ${item.info.cons}</p>
            </div>
        `;
        container.appendChild(plotDiv);
        
        // Render plot
        const plotData = JSON.parse(item.plot);
        Plotly.newPlot(`compare-plot-${index}`, plotData.data, plotData.layout, {
            responsive: true,
            displayModeBar: true,
            displaylogo: false,
            modeBarButtonsToRemove: ['pan2d', 'lasso2d', 'select2d']
        }).then(() => {
            // Add animation to each compare plot
            setTimeout(() => animateLineDraw(`compare-plot-${index}`), index * 200);
        });
    });
}

// Download Plot
async function downloadPlot() {
    if (!currentData || !currentScheme) {
        alert('No plot to download. Please generate a visualization first.');
        return;
    }
    
    try {
        const response = await fetch(`/download/${currentScheme}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                data: currentData
            })
        });
        
        if (response.ok) {
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `${currentScheme}_${currentData}.png`;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            document.body.removeChild(a);
        } else {
            const result = await response.json();
            alert('Error: ' + result.error);
        }
    } catch (error) {
        alert('Error downloading plot: ' + error.message);
    }
}

// Input validation on keypress
document.addEventListener('DOMContentLoaded', function() {
    const input = document.getElementById('binaryInput');
    
    input.addEventListener('keypress', function(e) {
        if (e.key !== '0' && e.key !== '1') {
            e.preventDefault();
        }
    });
    
    input.addEventListener('paste', function(e) {
        e.preventDefault();
        const pastedText = (e.clipboardData || window.clipboardData).getData('text');
        const cleanedText = pastedText.replace(/[^01]/g, '').substring(0, 32);
        input.value = cleanedText;
    });
});

// Animate signal glow effect
function animateSignalGlow() {
    const plotDiv = document.getElementById('plot-container');
    if (!plotDiv) return;
    
    // Find all signal paths and add glow animation
    const paths = plotDiv.querySelectorAll('.scatterlayer path');
    paths.forEach(path => {
        if (path.style.stroke && path.style.stroke.includes('255')) {
            // Add pulsing glow effect
            let opacity = 0.8;
            let increasing = false;
            
            setInterval(() => {
                if (increasing) {
                    opacity += 0.02;
                    if (opacity >= 1) increasing = false;
                } else {
                    opacity -= 0.02;
                    if (opacity <= 0.8) increasing = true;
                }
                path.style.filter = `drop-shadow(0 0 ${5 + opacity * 10}px rgba(255, 0, 0, ${opacity}))`;
            }, 50);
        }
    });
}

// Add line drawing animation
function animateLineDraw(plotId) {
    const plotDiv = document.getElementById(plotId);
    if (!plotDiv) return;
    
    const paths = plotDiv.querySelectorAll('.scatterlayer path');
    paths.forEach(path => {
        const length = path.getTotalLength();
        path.style.strokeDasharray = length;
        path.style.strokeDashoffset = length;
        path.style.animation = 'drawLine 2s ease-out forwards';
    });
}

// Add CSS for line drawing animation
const style = document.createElement('style');
style.textContent = `
    @keyframes drawLine {
        to {
            stroke-dashoffset: 0;
        }
    }
`;
document.head.appendChild(style);

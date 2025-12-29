# Signal Visualizer

A Python-based web application for visualizing common digital communication signal encoding schemes.

## Features

- **Multiple Signal Schemes**: Unipolar, Polar, NRZ-L, NRZ-I, Manchester, Differential Manchester, AMI, Pseudo-Ternary, MLT-3, B8ZS, HDB3
- **Interactive Visualizations**: Generate and view waveforms with timing diagrams
- **Input Options**: Enter binary sequences or generate random data
- **Comparison Mode**: Compare multiple encoding schemes side-by-side
- **Downloadable Plots**: Save waveforms as images
- **Educational**: Clear explanations of encoding rules based on Forouzan's Data Communication

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your browser and navigate to `http://localhost:5000`

## Deployment

The application is ready to deploy on:
- Heroku
- Render
- PythonAnywhere

## Technologies

- **Backend**: Flask, Python
- **Visualization**: Plotly, Matplotlib
- **Frontend**: HTML, CSS, JavaScript

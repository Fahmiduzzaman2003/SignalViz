# 📡 Signal Visualizer

<div align="center">

![Signal Visualizer](https://img.shields.io/badge/Signal-Visualizer-FF0000?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11+-black?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0.0-black?style=for-the-badge&logo=flask)
![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)

**A stunning web application for visualizing digital communication signal encoding schemes**

*Based on Forouzan's Data Communication and Networking*

[Live Demo](#) • [Documentation](USER_GUIDE.md) • [Quick Start](QUICKSTART.md)

</div>

---

## ✨ Features

### 🎨 **Stunning Black & Red UI**
- Pure black background with pure red (#FF0000) accents
- Animated glowing effects and pulsing elements
- Smooth transitions and hover animations
- Responsive design for all devices

### 📊 **10 Encoding Schemes**
- **Unipolar NRZ** - Basic single-level encoding
- **Polar NRZ-L** - Two-level level encoding
- **Polar NRZ-I** - Two-level invert-on-ones
- **Manchester** - Self-clocking (Ethernet)
- **Differential Manchester** - Self-clocking with differential
- **AMI** - Alternate Mark Inversion
- **Pseudoternary** - Inverse of AMI
- **B8ZS** - Bipolar 8-Zero Substitution (T1 lines)
- **HDB3** - High-Density Bipolar 3 (E1 lines)
- **MLT-3** - Multi-Level Transmit (Fast Ethernet)

### 🎬 **Animated Visualizations**
- Pure red signal waveforms with glow effects
- Line drawing animations on plot generation
- Pulsing plot containers
- Interactive Plotly charts with zoom/pan
- Fill-under-curve for better visibility

### 🔧 **Powerful Features**
- ✅ Manual binary input or random generation
- ✅ Single scheme visualization
- ✅ Compare up to 4 schemes side-by-side
- ✅ Download high-resolution PNG images
- ✅ Educational descriptions for each scheme
- ✅ Real-time input validation
- ✅ Responsive mobile-friendly design

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/SignalViz.git
cd SignalViz

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# Windows CMD:
.venv\Scripts\activate.bat
# Linux/Mac:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

### Access the Application
Open your browser and navigate to: **http://localhost:5000**

---

## 📸 Screenshots

### Main Interface
<div align="center">
<img src="https://via.placeholder.com/800x400/000000/FF0000?text=Black+%26+Red+UI" alt="Main Interface">
</div>

### Signal Visualization
<div align="center">
<img src="https://via.placeholder.com/800x400/000000/FF0000?text=Animated+Red+Signals" alt="Signal Visualization">
</div>

### Comparison Mode
<div align="center">
<img src="https://via.placeholder.com/800x400/000000/FF0000?text=Compare+Multiple+Schemes" alt="Comparison Mode">
</div>

---

## 📚 Usage

### Visualize a Single Scheme
1. Enter binary data (e.g., `10110010`) or click "Random 8-bit"
2. Select an encoding scheme from the grid
3. Click "Visualize Signal"
4. View the animated waveform!

### Compare Multiple Schemes
1. Enter binary data
2. Switch to "Compare Schemes" tab
3. Select 2-4 encoding schemes
4. Click "Compare Signals"
5. See all waveforms side-by-side!

### Download Waveforms
- Click "Download PNG" to save high-resolution images (1600x800)
- Perfect for reports, presentations, and assignments

---

## 🛠️ Technologies

- **Backend:** Python 3.11, Flask 3.0
- **Signal Processing:** NumPy 1.26
- **Visualization:** Plotly 5.18
- **Image Export:** Kaleido 0.2.1
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Deployment:** Gunicorn (production-ready)

---

## 📖 Documentation

- [User Guide](USER_GUIDE.md) - Comprehensive guide with encoding details
- [Quick Start](QUICKSTART.md) - Get up and running in 5 minutes
- [Deployment Guide](DEPLOYMENT.md) - Deploy to Heroku/Render/PythonAnywhere
- [Encoding Reference](ENCODING_REFERENCE.md) - Visual reference for all schemes
- [Project Summary](PROJECT_SUMMARY.md) - Complete project overview

---

## 🎓 Educational Value

Perfect for:
- Computer Science students studying Data Communication
- Network Engineering courses
- Digital Signal Processing education
- Self-learning and exam preparation
- Teaching demonstrations

### Based on Forouzan's Textbook
All encoding schemes are implemented according to **"Data Communication and Networking" by Behrouz A. Forouzan**, Chapter 4 - Digital Transmission.

---

## 🌐 Deployment

### Deploy to Heroku
```bash
heroku create your-signal-visualizer
git push heroku main
heroku open
```

### Deploy to Render
1. Connect your GitHub repository
2. Build Command: `pip install -r requirements.txt`
3. Start Command: `gunicorn app:app`

### Deploy to PythonAnywhere
1. Upload files or clone from GitHub
2. Install dependencies: `pip install --user -r requirements.txt`
3. Configure WSGI file to point to `app.py`

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

---

## 🎨 Theme Customization

The application features a stunning black & red theme with:
- Pure black (#000000) background
- Pure red (#FF0000) accents and signals
- Animated glow effects
- Pulsing elements
- Smooth transitions

All colors can be customized in `static/style.css` using CSS variables.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Behrouz A. Forouzan** - For the comprehensive textbook
- **Plotly** - For excellent visualization library
- **Flask** - For the lightweight web framework
- All contributors and users of this educational tool

---

## 📧 Contact

For questions, issues, or suggestions:
- Open an [Issue](https://github.com/yourusername/SignalViz/issues)
- Submit a [Pull Request](https://github.com/yourusername/SignalViz/pulls)

---

<div align="center">

**Made with ❤️ for education in digital communications**

⭐ Star this repository if you find it helpful!

[Report Bug](https://github.com/yourusername/SignalViz/issues) • [Request Feature](https://github.com/yourusername/SignalViz/issues)

</div>

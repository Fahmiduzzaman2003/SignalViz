# Quick Start Guide

## Run Locally

1. **Install Python 3.11+** (if not already installed)

2. **Navigate to project directory:**
   ```bash
   cd SignalViz
   ```

3. **Create virtual environment:**
   ```bash
   python -m venv .venv
   ```

4. **Activate virtual environment:**
   - Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
   - Windows CMD: `.venv\Scripts\activate.bat`
   - Linux/Mac: `source .venv/bin/activate`

5. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

6. **Run the application:**
   ```bash
   python app.py
   ```

7. **Open browser:**
   Navigate to `http://localhost:5000`

## Quick Test

1. Click "Random 8-bit" to generate data
2. Select "Manchester" encoding
3. Click "Visualize Signal"
4. View the waveform!

## Compare Multiple Schemes

1. Enter binary data: `10110010`
2. Switch to "Compare Schemes" tab
3. Check: Manchester, Differential Manchester, NRZ-L
4. Click "Compare Signals"
5. See all three waveforms side-by-side!

## Example Sequences to Try

- `10101010` - Alternating pattern
- `00000000` - All zeros (test B8ZS/HDB3)
- `11110000` - Long runs
- `11011011` - Mixed pattern
- `10011001` - Symmetric pattern

## Features at a Glance

✅ 10 different encoding schemes  
✅ Interactive Plotly visualizations  
✅ Random data generation  
✅ Side-by-side comparison  
✅ Download waveforms as PNG  
✅ Educational information for each scheme  
✅ Based on Forouzan's textbook  

## Troubleshooting

**Application won't start?**
- Ensure Python 3.11+ is installed
- Check all dependencies are installed
- Try: `pip install -r requirements.txt --force-reinstall`

**Port 5000 already in use?**
- Edit `app.py`, change `port=5000` to another port
- Or stop other services using port 5000

**Plots not showing?**
- Ensure JavaScript is enabled
- Check browser console for errors
- Try Chrome or Firefox

## Next Steps

- Read [USER_GUIDE.md](USER_GUIDE.md) for detailed information
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for deployment instructions
- Explore all 10 encoding schemes
- Try comparison mode with different combinations

Enjoy learning about digital signal encoding! 📡

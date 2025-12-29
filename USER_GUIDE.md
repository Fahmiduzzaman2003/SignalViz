# Signal Visualizer - User Guide

## Overview

The Signal Visualizer is an educational web application designed to help students and professionals understand digital communication signal encoding schemes. Based on concepts from Behrouz A. Forouzan's "Data Communication and Networking" textbook.

## Features

### 1. Signal Encoding Schemes

The application supports 10 different encoding schemes:

#### **Unipolar NRZ**
- Simple encoding using only positive voltage
- Binary 1 → Positive voltage
- Binary 0 → Zero voltage
- Used in legacy systems, has DC component issues

#### **Polar NRZ-L (Level)**
- Uses both positive and negative voltages
- Binary 1 → Positive voltage
- Binary 0 → Negative voltage
- No DC component, but synchronization issues with long runs

#### **Polar NRZ-I (Invert)**
- Differential encoding
- Binary 1 → Transition (invert signal)
- Binary 0 → No transition
- Better for error detection

#### **Manchester**
- Self-clocking encoding (used in Ethernet)
- Binary 1 → Low-to-high transition at bit center
- Binary 0 → High-to-low transition at bit center
- Requires double bandwidth but excellent synchronization

#### **Differential Manchester**
- Used in Token Ring networks
- Binary 0 → Transition at bit start + transition at middle
- Binary 1 → No transition at start + transition at middle
- Better noise immunity than Manchester

#### **AMI (Alternate Mark Inversion)**
- Three-level encoding
- Binary 0 → Zero voltage
- Binary 1 → Alternating +1/-1 voltage
- Good for error detection (violation detection)

#### **Pseudoternary**
- Inverse of AMI
- Binary 1 → Zero voltage
- Binary 0 → Alternating +1/-1 voltage
- Similar benefits to AMI

#### **B8ZS (Bipolar 8-Zero Substitution)**
- Enhanced AMI for better synchronization
- Substitutes pattern 000VB0VB for 8 consecutive zeros
- V = Violation (same polarity as previous)
- B = Bipolar (opposite polarity)
- Used in T1 lines (North America)

#### **HDB3 (High-Density Bipolar 3)**
- European alternative to B8ZS
- Substitutes for 4 consecutive zeros:
  - If odd pulses since last substitution: 000V
  - If even pulses: B00V
- Used in E1 lines (Europe)

#### **MLT-3 (Multi-Level Transmit)**
- Three voltage levels: +1, 0, -1
- Transition on 1, no change on 0
- Cycles: +1 → 0 → -1 → 0 → +1
- Used in 100BASE-TX (Fast Ethernet)
- Reduced EMI and bandwidth

## How to Use

### Single Scheme Visualization

1. **Enter Binary Data**
   - Type a binary sequence (0s and 1s) in the input field
   - Or click "Random 8-bit" or "Random 16-bit" buttons
   - Maximum 32 bits allowed

2. **Select Encoding Scheme**
   - Click on any scheme card in the grid
   - The card will highlight when selected

3. **Generate Visualization**
   - Click "Visualize Signal" button
   - The waveform will appear with:
     - Timing diagram with bit boundaries
     - Voltage levels clearly marked
     - Binary data displayed above the waveform
     - Scheme description and characteristics

4. **Download Image**
   - Click "Download PNG" to save the waveform as an image
   - Useful for reports and presentations

### Comparison Mode

1. **Switch to Compare Tab**
   - Click "Compare Schemes" tab

2. **Select Multiple Schemes**
   - Check 2-4 encoding schemes
   - Each will be visualized with the same data

3. **Generate Comparison**
   - Click "Compare Signals" button
   - All selected schemes appear side-by-side
   - Easy to compare characteristics and waveforms

## Understanding the Waveforms

### Reading the Plots

- **X-axis**: Time in bit periods (0, 1, 2, 3, ...)
- **Y-axis**: Voltage levels (-1, 0, +1)
- **Gray dashed lines**: Bit boundaries
- **Numbers above**: Binary data being encoded

### Signal Characteristics

Each scheme has trade-offs:

| Characteristic | Best Schemes | Worst Schemes |
|----------------|--------------|---------------|
| **Self-clocking** | Manchester, Differential Manchester | NRZ-L, NRZ-I |
| **Bandwidth efficiency** | NRZ-L, NRZ-I | Manchester, Differential Manchester |
| **No DC component** | Polar NRZ-L, AMI, B8ZS, HDB3 | Unipolar NRZ |
| **Error detection** | AMI, B8ZS, HDB3 | Unipolar, Polar |
| **Simplicity** | Unipolar NRZ, Polar NRZ-L | B8ZS, HDB3 |

## Educational Tips

### For Students

1. **Start Simple**: Begin with Unipolar and Polar NRZ-L to understand basics
2. **Compare Similar**: Compare NRZ-L vs NRZ-I to see differential encoding
3. **Study Transitions**: Focus on Manchester schemes to understand self-clocking
4. **Analyze Patterns**: Use B8ZS/HDB3 with long zero sequences (e.g., 00000000)
5. **Test Edge Cases**: Try sequences like "10101010" vs "11110000"

### Common Test Sequences

- **Alternating**: "10101010" - Shows transition frequency
- **Long runs**: "11110000" - Tests synchronization
- **All zeros**: "00000000" - Critical for B8ZS/HDB3
- **Mixed**: "11001100" - General testing

### Exam Preparation

1. Understand each scheme's rules thoroughly
2. Practice drawing waveforms by hand
3. Know the advantages/disadvantages
4. Understand real-world applications
5. Compare bandwidth requirements

## Technical Details

### Timing and Synchronization

- **Bit duration**: Each bit occupies one time unit
- **Transitions**: Some schemes guarantee transitions for clock recovery
- **Bandwidth**: Manchester schemes require 2x bandwidth of NRZ

### Voltage Levels

- **Unipolar**: 0 to +V (typically 0 to +5V)
- **Polar**: -V to +V (typically -5V to +5V)
- **Bipolar**: Three levels: -V, 0, +V

### Applications

- **Ethernet**: Manchester encoding
- **Token Ring**: Differential Manchester
- **T1 Lines**: B8ZS
- **E1 Lines**: HDB3
- **Fast Ethernet**: MLT-3
- **USB**: NRZI with bit stuffing

## Troubleshooting

### Common Issues

**"Data must contain only 0s and 1s"**
- Remove any spaces or other characters
- Only enter 0 and 1

**"Maximum 32 bits allowed"**
- Shorten your sequence
- For longer sequences, split into chunks

**Plot not appearing**
- Check browser console for errors
- Refresh the page
- Ensure JavaScript is enabled

**Download not working**
- Ensure plot is generated first
- Check browser download settings
- May not work in some browsers (use Chrome/Firefox)

## Additional Resources

### Recommended Reading

1. **Forouzan, B. A.** - Data Communication and Networking (5th Edition)
   - Chapter 4: Digital Transmission
   - Chapter 5: Analog Transmission

2. **Stallings, W.** - Data and Computer Communications
   - Chapter 5: Signal Encoding Techniques

### Online Resources

- IEEE Standards for various encoding schemes
- Network protocol specifications (RFCs)
- Educational videos on digital signaling

## Feedback and Support

This is an educational tool. If you find any issues or have suggestions:
- Report bugs via GitHub issues
- Suggest new features
- Contribute improvements

## Credits

**Developed by**: AI-Assisted Development
**Based on**: Forouzan's Data Communication and Networking
**Technologies**: Flask, Python, Plotly, JavaScript
**License**: Open Source (Educational Use)

---

**Version**: 1.0.0  
**Last Updated**: December 2025

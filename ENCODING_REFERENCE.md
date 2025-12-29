# Signal Encoding Examples Reference

## Example Input: 10110010

### Visual Representations

Below are descriptions of how each encoding scheme would encode the binary sequence `10110010`:

---

## 1. Unipolar NRZ
```
Binary: 1  0  1  1  0  0  1  0
        │  │  │  │  │  │  │  │
Level:  1──0──1──1──0──0──1──0──
        ▄▄▄   ▄▄▄▄▄▄      ▄▄▄
```
**Pattern**: High=1, Low=0

---

## 2. Polar NRZ-L
```
Binary: 1  0  1  1  0  0  1  0
        │  │  │  │  │  │  │  │
Level:  1──(-1)─1──1──(-1)(-1)─1──(-1)
        ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
```
**Pattern**: High=1, Low=-1

---

## 3. Polar NRZ-I (starts at +1)
```
Binary: 1  0  1  1  0  0  1  0
        │  │  │  │  │  │  │  │
Invert: ↓     ↓  ↓        ↓
Level:  (-1)─(-1)─1──(-1)(-1)(-1)─1──1──
```
**Pattern**: Invert on 1, no change on 0

---

## 4. Manchester
```
Binary: 1     0     1     1     0     0     1     0
        │     │     │     │     │     │     │     │
Level:  ▄▄▄   ▄▄▄   ▄▄▄   ▄▄▄   ▄▄▄   ▄▄▄   ▄▄▄   ▄▄▄
        │ ▔▔▔│▔▔▔ │ ▔▔▔│ ▔▔▔│▔▔▔ │▔▔▔ │ ▔▔▔│▔▔▔ │
        ↑     ↓     ↑     ↑     ↓     ↓     ↑     ↓
```
**Pattern**: 1=↑, 0=↓ (transition at middle)

---

## 5. Differential Manchester
```
Binary: 1     0     1     1     0     0     1     0
        │     │     │     │     │     │     │     │
Start:  no    yes   no    no    yes   yes   no    yes
Mid:    yes   yes   yes   yes   yes   yes   yes   yes
```
**Pattern**: 0=transition at start, always transition at middle

---

## 6. AMI (Alternate Mark Inversion)
```
Binary: 1  0  1  1  0  0  1  0
        │  │  │  │  │  │  │  │
Level:  1──0──(-1)─1──0──0──(-1)─0──
        ▄▄▄      ▄▄▄         
           ▔▔▔▔▔   ▔▔▔▔▔▔▔▔▔▔▔▔
```
**Pattern**: 0=zero, 1=alternating +1/-1

---

## 7. Pseudoternary
```
Binary: 1  0  1  1  0  0  1  0
        │  │  │  │  │  │  │  │
Level:  0──1──0──0──(-1)─1──0──(-1)
           ▄▄▄            ▄▄▄
        ▔▔▔   ▔▔▔▔▔▔▔▔▔▔   ▔▔▔
```
**Pattern**: 1=zero, 0=alternating +1/-1

---

## 8. B8ZS Example: 10000000 (eight zeros)
```
Binary: 1  0  0  0  0  0  0  0  0
        │  │  │  │  │  │  │  │  │
Normal: 1──0──0──0──0──0──0──0──0
        
B8ZS:   1──0──0──0──V──B──0──V──B
        ▄▄▄            ▄▄▄      ▄▄▄
           ▔▔▔▔▔▔▔▔▔▔▔   ▔▔▔▔▔▔   
```
**Substitution**: 00000000 → 000VB0VB  
V=Violation (same polarity), B=Bipolar (opposite)

---

## 9. HDB3 Example: 10000100 (four zeros)
```
Binary: 1  0  0  0  0  1  0  0
        │  │  │  │  │  │  │  │
Normal: 1──0──0──0──0──(-1)─0──0
        
HDB3:   1──0──0──0──V──(-1)─0──0
```
**Substitution**: Depends on pulse count  
Odd pulses: 000V | Even pulses: B00V

---

## 10. MLT-3: 10110010
```
Binary: 1  0  1  1  0  0  1  0
        │  │  │  │  │  │  │  │
Level:  1──1──0──(-1)(-1)(-1)─0──0──
        ▄▄▄▄▄▄▄▄▄               
              ▔▔▔▔▔▔▔▔▔▔▔▔▔
```
**Pattern**: Transition on 1 in cycle +1→0→-1→0→+1

---

## Comparison Table

| Scheme | Levels | Self-Clocking | DC Component | Bandwidth |
|--------|--------|---------------|--------------|-----------|
| Unipolar NRZ | 2 (0, +1) | ❌ | Yes | 1× |
| Polar NRZ-L | 2 (-1, +1) | ❌ | No | 1× |
| Polar NRZ-I | 2 (-1, +1) | ❌ | No | 1× |
| Manchester | 2 (-1, +1) | ✅ | No | 2× |
| Diff. Manchester | 2 (-1, +1) | ✅ | No | 2× |
| AMI | 3 (-1, 0, +1) | ❌ | No | 1× |
| Pseudoternary | 3 (-1, 0, +1) | ❌ | No | 1× |
| B8ZS | 3 (-1, 0, +1) | ✅ | No | 1× |
| HDB3 | 3 (-1, 0, +1) | ✅ | No | 1× |
| MLT-3 | 3 (-1, 0, +1) | ❌ | No | 0.67× |

---

## Special Test Cases

### All Zeros: 00000000
- **Problem**: Synchronization loss in NRZ schemes
- **Solution**: B8ZS/HDB3 substitute patterns
- **B8ZS**: 000VB0VB (single substitution)
- **HDB3**: 000V 000V (two substitutions)

### All Ones: 11111111
- **AMI**: Alternates +1, -1, +1, -1, +1, -1, +1, -1
- **Manchester**: Constant ↑↑↑↑↑↑↑↑ transitions
- **NRZ-I**: Alternates continuously

### Alternating: 10101010
- **NRZ-I**: Changes every bit (maximum transitions)
- **Manchester**: ↑↓↑↓↑↓↑↓ (maximum transitions)
- **MLT-3**: Cycles through all three levels

---

## Real-World Applications

### Ethernet (10BASE-T)
- **Encoding**: Manchester
- **Reason**: Self-clocking, reliable

### Fast Ethernet (100BASE-TX)
- **Encoding**: MLT-3
- **Reason**: Reduced EMI, bandwidth efficient

### T1 Lines (North America)
- **Encoding**: B8ZS
- **Reason**: No long zero runs, synchronization

### E1 Lines (Europe)
- **Encoding**: HDB3
- **Reason**: Similar to B8ZS, regional standard

### Token Ring
- **Encoding**: Differential Manchester
- **Reason**: Better noise immunity

### USB 2.0
- **Encoding**: NRZI with bit stuffing
- **Reason**: Simple, effective

---

## Quick Reference Card

### When to Use Each Scheme

**Need self-clocking?**
→ Manchester, Differential Manchester, B8ZS, HDB3

**Need bandwidth efficiency?**
→ NRZ-L, NRZ-I, MLT-3

**Need error detection?**
→ AMI, B8ZS, HDB3

**Need simplicity?**
→ Unipolar NRZ, Polar NRZ-L

**Need to handle long zero runs?**
→ B8ZS, HDB3

**Need low EMI?**
→ MLT-3

---

## Encoding Algorithm Quick Guide

### NRZ-L
```python
for bit in data:
    signal = +1 if bit == '1' else -1
```

### NRZ-I
```python
current = +1
for bit in data:
    if bit == '1':
        current = -current
    signal = current
```

### Manchester
```python
for bit in data:
    if bit == '1':
        signal = [-1, +1]  # Low to High
    else:
        signal = [+1, -1]  # High to Low
```

### AMI
```python
last_pulse = -1
for bit in data:
    if bit == '0':
        signal = 0
    else:
        last_pulse = -last_pulse
        signal = last_pulse
```

---

**Use this reference while working with the Signal Visualizer application!**

For interactive visualizations, use the web application at http://localhost:5000

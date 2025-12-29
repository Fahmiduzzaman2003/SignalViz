"""
Signal Encoding Algorithms
Based on Forouzan's Data Communication and Networking
"""

import numpy as np

class SignalEncoder:
    """Class containing all digital signal encoding schemes"""
    
    def __init__(self, data, bit_duration=1.0):
        """
        Initialize encoder with binary data
        Args:
            data: string of binary digits (e.g., "10110")
            bit_duration: duration of each bit in time units
        """
        self.data = data
        self.bit_duration = bit_duration
        self.num_bits = len(data)
        
    def get_time_axis(self, samples_per_bit=100):
        """Generate time axis for plotting"""
        total_time = self.num_bits * self.bit_duration
        return np.linspace(0, total_time, self.num_bits * samples_per_bit)
    
    def unipolar_nrz(self):
        """
        Unipolar NRZ (Non-Return to Zero)
        - Binary 1: positive voltage
        - Binary 0: zero voltage
        """
        signal = []
        time = []
        
        for i, bit in enumerate(self.data):
            t_start = i * self.bit_duration
            t_end = (i + 1) * self.bit_duration
            
            time.extend([t_start, t_end])
            voltage = 1 if bit == '1' else 0
            signal.extend([voltage, voltage])
        
        return np.array(time), np.array(signal)
    
    def polar_nrz_l(self):
        """
        Polar NRZ-L (Level)
        - Binary 1: positive voltage
        - Binary 0: negative voltage
        """
        signal = []
        time = []
        
        for i, bit in enumerate(self.data):
            t_start = i * self.bit_duration
            t_end = (i + 1) * self.bit_duration
            
            time.extend([t_start, t_end])
            voltage = 1 if bit == '1' else -1
            signal.extend([voltage, voltage])
        
        return np.array(time), np.array(signal)
    
    def polar_nrz_i(self):
        """
        Polar NRZ-I (Invert on ones)
        - Binary 1: transition (invert)
        - Binary 0: no transition
        """
        signal = []
        time = []
        current_level = 1  # Start with positive
        
        for i, bit in enumerate(self.data):
            t_start = i * self.bit_duration
            t_end = (i + 1) * self.bit_duration
            
            if bit == '1':
                current_level = -current_level  # Invert on 1
            
            time.extend([t_start, t_end])
            signal.extend([current_level, current_level])
        
        return np.array(time), np.array(signal)
    
    def manchester(self):
        """
        Manchester Encoding
        - Binary 1: transition from low to high in middle
        - Binary 0: transition from high to low in middle
        """
        signal = []
        time = []
        
        for i, bit in enumerate(self.data):
            t_start = i * self.bit_duration
            t_mid = t_start + self.bit_duration / 2
            t_end = (i + 1) * self.bit_duration
            
            if bit == '1':
                # Low to High
                time.extend([t_start, t_mid, t_mid, t_end])
                signal.extend([-1, -1, 1, 1])
            else:
                # High to Low
                time.extend([t_start, t_mid, t_mid, t_end])
                signal.extend([1, 1, -1, -1])
        
        return np.array(time), np.array(signal)
    
    def differential_manchester(self):
        """
        Differential Manchester Encoding
        - Binary 1: no transition at beginning, transition at middle
        - Binary 0: transition at beginning, transition at middle
        """
        signal = []
        time = []
        current_level = -1  # Start low
        
        for i, bit in enumerate(self.data):
            t_start = i * self.bit_duration
            t_mid = t_start + self.bit_duration / 2
            t_end = (i + 1) * self.bit_duration
            
            if bit == '0':
                # Transition at beginning
                current_level = -current_level
            
            # First half
            time.extend([t_start, t_mid])
            signal.extend([current_level, current_level])
            
            # Transition at middle (always)
            current_level = -current_level
            
            # Second half
            time.extend([t_mid, t_end])
            signal.extend([current_level, current_level])
        
        return np.array(time), np.array(signal)
    
    def ami(self):
        """
        Alternate Mark Inversion (AMI)
        - Binary 0: zero voltage
        - Binary 1: alternating positive and negative voltage
        """
        signal = []
        time = []
        last_one_level = -1  # Track last '1' polarity
        
        for i, bit in enumerate(self.data):
            t_start = i * self.bit_duration
            t_end = (i + 1) * self.bit_duration
            
            time.extend([t_start, t_end])
            
            if bit == '0':
                signal.extend([0, 0])
            else:
                last_one_level = -last_one_level
                signal.extend([last_one_level, last_one_level])
        
        return np.array(time), np.array(signal)
    
    def pseudoternary(self):
        """
        Pseudoternary
        - Binary 1: zero voltage
        - Binary 0: alternating positive and negative voltage
        """
        signal = []
        time = []
        last_zero_level = -1  # Track last '0' polarity
        
        for i, bit in enumerate(self.data):
            t_start = i * self.bit_duration
            t_end = (i + 1) * self.bit_duration
            
            time.extend([t_start, t_end])
            
            if bit == '1':
                signal.extend([0, 0])
            else:
                last_zero_level = -last_zero_level
                signal.extend([last_zero_level, last_zero_level])
        
        return np.array(time), np.array(signal)
    
    def b8zs(self):
        """
        Bipolar 8-Zero Substitution (B8ZS)
        AMI encoding with substitution for 8 consecutive zeros
        Substitution pattern depends on polarity of last pulse
        """
        signal = []
        time = []
        last_pulse = -1
        
        i = 0
        while i < self.num_bits:
            t_start = i * self.bit_duration
            t_end = (i + 1) * self.bit_duration
            
            # Check for 8 consecutive zeros
            if i <= self.num_bits - 8 and self.data[i:i+8] == '00000000':
                # B8ZS substitution: 000VB0VB
                # V = violation (same polarity as last pulse)
                # B = bipolar (opposite polarity)
                violation = last_pulse
                bipolar = -last_pulse
                
                pattern = [0, 0, 0, violation, bipolar, 0, violation, bipolar]
                
                for j, val in enumerate(pattern):
                    t = i * self.bit_duration + j * self.bit_duration
                    time.extend([t, t + self.bit_duration])
                    signal.extend([val, val])
                
                last_pulse = bipolar
                i += 8
            else:
                bit = self.data[i]
                time.extend([t_start, t_end])
                
                if bit == '0':
                    signal.extend([0, 0])
                else:
                    last_pulse = -last_pulse
                    signal.extend([last_pulse, last_pulse])
                i += 1
        
        return np.array(time), np.array(signal)
    
    def hdb3(self):
        """
        High-Density Bipolar 3 (HDB3)
        AMI encoding with substitution for 4 consecutive zeros
        """
        signal = []
        time = []
        last_pulse = -1
        ones_count = 0  # Count of ones since last substitution
        
        i = 0
        while i < self.num_bits:
            t_start = i * self.bit_duration
            t_end = (i + 1) * self.bit_duration
            
            # Check for 4 consecutive zeros
            if i <= self.num_bits - 4 and self.data[i:i+4] == '0000':
                if ones_count % 2 == 1:
                    # Odd number of ones: substitute with 000V
                    pattern = [0, 0, 0, last_pulse]  # V has same polarity (violation)
                else:
                    # Even number of ones: substitute with B00V
                    last_pulse = -last_pulse
                    pattern = [last_pulse, 0, 0, last_pulse]
                
                ones_count = 0
                
                for j, val in enumerate(pattern):
                    t = i * self.bit_duration + j * self.bit_duration
                    time.extend([t, t + self.bit_duration])
                    signal.extend([val, val])
                
                i += 4
            else:
                bit = self.data[i]
                time.extend([t_start, t_end])
                
                if bit == '0':
                    signal.extend([0, 0])
                else:
                    last_pulse = -last_pulse
                    signal.extend([last_pulse, last_pulse])
                    ones_count += 1
                i += 1
        
        return np.array(time), np.array(signal)
    
    def mlt3(self):
        """
        Multi-Level Transmit 3 (MLT-3)
        Uses three voltage levels: +1, 0, -1
        Transition on 1, no transition on 0
        Cycles through: +1 -> 0 -> -1 -> 0 -> +1
        """
        signal = []
        time = []
        levels = [1, 0, -1, 0]  # Cycle pattern
        current_index = 0
        current_level = 0
        
        for i, bit in enumerate(self.data):
            t_start = i * self.bit_duration
            t_end = (i + 1) * self.bit_duration
            
            if bit == '1':
                # Move to next level in cycle
                if current_level == 0 and current_index == 1:
                    # At 0 going up
                    current_index = 0
                    current_level = 1
                elif current_level == 1:
                    # At +1, go down
                    current_index = 1
                    current_level = 0
                elif current_level == 0 and current_index == 3:
                    # At 0 going down
                    current_index = 2
                    current_level = -1
                elif current_level == -1:
                    # At -1, go up
                    current_index = 3
                    current_level = 0
                else:
                    # Start case
                    current_level = 1
                    current_index = 0
            
            time.extend([t_start, t_end])
            signal.extend([current_level, current_level])
        
        return np.array(time), np.array(signal)
    
    @staticmethod
    def get_scheme_info():
        """Return information about each encoding scheme"""
        return {
            'unipolar_nrz': {
                'name': 'Unipolar NRZ',
                'description': 'Uses only positive voltage. 1 = positive, 0 = zero voltage.',
                'pros': 'Simple implementation',
                'cons': 'DC component, no synchronization'
            },
            'polar_nrz_l': {
                'name': 'Polar NRZ-L',
                'description': 'Level encoding. 1 = positive voltage, 0 = negative voltage.',
                'pros': 'No DC component, simple',
                'cons': 'Synchronization issues with long runs'
            },
            'polar_nrz_i': {
                'name': 'Polar NRZ-I',
                'description': 'Invert on ones. Transition for 1, no transition for 0.',
                'pros': 'Better error detection',
                'cons': 'Synchronization issues with long zeros'
            },
            'manchester': {
                'name': 'Manchester',
                'description': '1 = low-to-high transition, 0 = high-to-low transition at bit center.',
                'pros': 'Self-clocking, no DC component',
                'cons': 'Requires double bandwidth'
            },
            'differential_manchester': {
                'name': 'Differential Manchester',
                'description': '0 = transition at start, 1 = no transition at start. Always transition at middle.',
                'pros': 'Self-clocking, better noise immunity',
                'cons': 'Requires double bandwidth'
            },
            'ami': {
                'name': 'AMI (Alternate Mark Inversion)',
                'description': '0 = zero voltage, 1 = alternating +/- voltage.',
                'pros': 'No DC component, error detection',
                'cons': 'Synchronization issues with long zeros'
            },
            'pseudoternary': {
                'name': 'Pseudoternary',
                'description': '1 = zero voltage, 0 = alternating +/- voltage.',
                'pros': 'No DC component',
                'cons': 'Synchronization issues'
            },
            'b8zs': {
                'name': 'B8ZS (Bipolar 8-Zero Substitution)',
                'description': 'AMI with substitution pattern (000VB0VB) for 8 consecutive zeros.',
                'pros': 'Solves synchronization issue, no DC',
                'cons': 'More complex encoding'
            },
            'hdb3': {
                'name': 'HDB3 (High-Density Bipolar 3)',
                'description': 'AMI with substitution for 4 consecutive zeros (000V or B00V).',
                'pros': 'Better synchronization, no long zero runs',
                'cons': 'Complex encoding rules'
            },
            'mlt3': {
                'name': 'MLT-3 (Multi-Level Transmit)',
                'description': 'Three levels (+1, 0, -1). Transition on 1, no change on 0.',
                'pros': 'Reduced bandwidth, less EMI',
                'cons': 'No self-clocking'
            }
        }

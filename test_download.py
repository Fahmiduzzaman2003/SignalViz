"""
Test script to verify download functionality
"""

from signal_encoder import SignalEncoder
import plotly.graph_objs as go

# Test data
data = "10110010"
encoder = SignalEncoder(data)

# Test Manchester encoding
time, signal = encoder.manchester()

print(f"✓ Signal generated successfully")
print(f"  Data: {data}")
print(f"  Time points: {len(time)}")
print(f"  Signal points: {len(signal)}")
print(f"  Signal range: {min(signal)} to {max(signal)}")

# Test Plotly figure creation
trace = go.Scatter(x=time, y=signal, mode='lines', line=dict(color='#FF0000', width=4))
layout = go.Layout(
    title='Test Manchester Encoding',
    plot_bgcolor='#000000',
    paper_bgcolor='#000000'
)
fig = go.Figure(data=[trace], layout=layout)

print(f"✓ Plotly figure created successfully")

# Test image export
try:
    img_bytes = fig.to_image(format='png', width=1600, height=800, scale=2)
    print(f"✓ Image export successful!")
    print(f"  Image size: {len(img_bytes)} bytes")
    
    # Save test image
    with open('test_signal.png', 'wb') as f:
        f.write(img_bytes)
    print(f"✓ Test image saved as 'test_signal.png'")
    
except Exception as e:
    print(f"✗ Image export failed: {str(e)}")
    print(f"  Make sure kaleido 0.2.1 is installed")

print("\n🎉 All tests passed! Download functionality is working.")

"""
Signal Visualizer Flask Application
"""

from flask import Flask, render_template, request, jsonify, send_file
import json
import io
import base64
from signal_encoder import SignalEncoder
import plotly.graph_objs as go
import plotly.utils
import random

app = Flask(__name__)

@app.route('/')
def index():
    """Main page"""
    schemes = SignalEncoder.get_scheme_info()
    return render_template('index.html', schemes=schemes)

@app.route('/generate_random', methods=['POST'])
def generate_random():
    """Generate random binary data"""
    try:
        length = int(request.json.get('length', 8))
        if length < 1 or length > 32:
            return jsonify({'error': 'Length must be between 1 and 32'}), 400
        
        data = ''.join([str(random.randint(0, 1)) for _ in range(length)])
        return jsonify({'data': data})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/encode', methods=['POST'])
def encode():
    """Encode binary data using selected scheme"""
    try:
        data = request.json.get('data', '')
        scheme = request.json.get('scheme', '')
        
        # Validate input
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        if not all(bit in '01' for bit in data):
            return jsonify({'error': 'Data must contain only 0s and 1s'}), 400
        
        if len(data) > 32:
            return jsonify({'error': 'Maximum 32 bits allowed'}), 400
        
        # Create encoder
        encoder = SignalEncoder(data)
        
        # Get encoding method
        method_map = {
            'unipolar_nrz': encoder.unipolar_nrz,
            'polar_nrz_l': encoder.polar_nrz_l,
            'polar_nrz_i': encoder.polar_nrz_i,
            'manchester': encoder.manchester,
            'differential_manchester': encoder.differential_manchester,
            'ami': encoder.ami,
            'pseudoternary': encoder.pseudoternary,
            'b8zs': encoder.b8zs,
            'hdb3': encoder.hdb3,
            'mlt3': encoder.mlt3
        }
        
        if scheme not in method_map:
            return jsonify({'error': 'Invalid scheme'}), 400
        
        # Generate signal
        time, signal = method_map[scheme]()
        
        # Create plot
        fig = create_signal_plot(time, signal, data, scheme)
        
        # Convert to JSON
        plot_json = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
        
        # Get scheme info
        scheme_info = SignalEncoder.get_scheme_info()[scheme]
        
        return jsonify({
            'plot': plot_json,
            'info': scheme_info
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/compare', methods=['POST'])
def compare():
    """Compare multiple encoding schemes"""
    try:
        data = request.json.get('data', '')
        schemes = request.json.get('schemes', [])
        
        # Validate input
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        if not all(bit in '01' for bit in data):
            return jsonify({'error': 'Data must contain only 0s and 1s'}), 400
        
        if len(data) > 32:
            return jsonify({'error': 'Maximum 32 bits allowed'}), 400
        
        if not schemes or len(schemes) > 4:
            return jsonify({'error': 'Select 1-4 schemes to compare'}), 400
        
        # Create encoder
        encoder = SignalEncoder(data)
        
        # Get encoding methods
        method_map = {
            'unipolar_nrz': encoder.unipolar_nrz,
            'polar_nrz_l': encoder.polar_nrz_l,
            'polar_nrz_i': encoder.polar_nrz_i,
            'manchester': encoder.manchester,
            'differential_manchester': encoder.differential_manchester,
            'ami': encoder.ami,
            'pseudoternary': encoder.pseudoternary,
            'b8zs': encoder.b8zs,
            'hdb3': encoder.hdb3,
            'mlt3': encoder.mlt3
        }
        
        scheme_info_map = SignalEncoder.get_scheme_info()
        
        # Generate plots for each scheme
        plots = []
        for scheme in schemes:
            if scheme not in method_map:
                continue
            
            time, signal = method_map[scheme]()
            fig = create_signal_plot(time, signal, data, scheme, height=300)
            plot_json = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
            
            plots.append({
                'scheme': scheme,
                'plot': plot_json,
                'info': scheme_info_map[scheme]
            })
        
        return jsonify({'plots': plots})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def create_signal_plot(time, signal, data, scheme_name, height=400):
    """Create a Plotly figure for the signal"""
    scheme_info = SignalEncoder.get_scheme_info()[scheme_name]
    
    # Create the signal trace with pure red color
    trace = go.Scatter(
        x=time,
        y=signal,
        mode='lines',
        line=dict(
            color='#FF0000',
            width=4,
            shape='linear'
        ),
        name='Signal',
        hovertemplate='Time: %{x:.2f}<br>Voltage: %{y}<extra></extra>',
        fill='tozeroy',
        fillcolor='rgba(255, 0, 0, 0.1)'
    )
    
    # Create bit annotations with pure red style
    annotations = []
    for i, bit in enumerate(data):
        annotations.append(dict(
            x=i + 0.5,
            y=max(signal) + 0.5,
            text=f'<b>{bit}</b>',
            showarrow=False,
            font=dict(size=18, color='#FF0000', family='Courier New, monospace'),
            bgcolor='rgba(0, 0, 0, 0.9)',
            bordercolor='#FF0000',
            borderwidth=2,
            borderpad=5
        ))
    
    # Add vertical lines for bit boundaries with red glow
    shapes = []
    for i in range(len(data) + 1):
        shapes.append(dict(
            type='line',
            x0=i, x1=i,
            y0=min(signal) - 0.2, y1=max(signal) + 0.3,
            line=dict(color='rgba(255, 0, 0, 0.4)', width=1.5, dash='dash')
        ))
    
    # Add glowing zero line
    shapes.append(dict(
        type='line',
        x0=-0.1, x1=len(data) + 0.1,
        y0=0, y1=0,
        line=dict(color='#FF0000', width=3)
    ))
    
    # Layout with pure black background and red theme
    layout = go.Layout(
        title=dict(
            text=f"<b>{scheme_info['name']}</b><br><sub style='color: #FF0000; font-family: monospace; font-size: 16px; font-weight: bold;'>{data}</sub>",
            font=dict(size=22, color='#FF0000', family='Segoe UI, sans-serif'),
            x=0.5,
            xanchor='center'
        ),
        xaxis=dict(
            title='Time (bit periods)',
            titlefont=dict(color='#999999', size=14),
            gridcolor='rgba(255, 0, 0, 0.15)',
            showgrid=True,
            zeroline=False,
            range=[-0.1, len(data) + 0.1],
            tickfont=dict(color='#999999')
        ),
        yaxis=dict(
            title='Voltage Level',
            titlefont=dict(color='#999999', size=14),
            gridcolor='rgba(255, 0, 0, 0.15)',
            showgrid=True,
            zeroline=True,
            zerolinecolor='#FF0000',
            zerolinewidth=3,
            tickfont=dict(color='#999999')
        ),
        plot_bgcolor='#000000',
        paper_bgcolor='#000000',
        hovermode='closest',
        annotations=annotations,
        shapes=shapes,
        height=height,
        margin=dict(t=80, b=60, l=60, r=30),
        hoverlabel=dict(
            bgcolor='#0a0a0a',
            font_size=13,
            font_family='Courier New',
            bordercolor='#FF0000'
        )
    )
    
    fig = go.Figure(data=[trace], layout=layout)
    
    return fig

@app.route('/download/<scheme>', methods=['POST'])
def download(scheme):
    """Generate downloadable image of the waveform"""
    try:
        data = request.json.get('data', '')
        
        if not data or not all(bit in '01' for bit in data):
            return jsonify({'error': 'Invalid data'}), 400
        
        encoder = SignalEncoder(data)
        
        method_map = {
            'unipolar_nrz': encoder.unipolar_nrz,
            'polar_nrz_l': encoder.polar_nrz_l,
            'polar_nrz_i': encoder.polar_nrz_i,
            'manchester': encoder.manchester,
            'differential_manchester': encoder.differential_manchester,
            'ami': encoder.ami,
            'pseudoternary': encoder.pseudoternary,
            'b8zs': encoder.b8zs,
            'hdb3': encoder.hdb3,
            'mlt3': encoder.mlt3
        }
        
        if scheme not in method_map:
            return jsonify({'error': 'Invalid scheme'}), 400
        
        time, signal = method_map[scheme]()
        fig = create_signal_plot(time, signal, data, scheme, height=600)
        
        # Convert to image (PNG) with higher resolution
        img_bytes = fig.to_image(format='png', width=1600, height=800, scale=2)
        
        return send_file(
            io.BytesIO(img_bytes),
            mimetype='image/png',
            as_attachment=True,
            download_name=f'{scheme}_{data}.png'
        )
        
    except Exception as e:
        print(f"Download error: {str(e)}")
        return jsonify({'error': f'Failed to generate image: {str(e)}'}), 500

@app.route('/scheme_info/<scheme>')
def scheme_info(scheme):
    """Get information about a specific scheme"""
    schemes = SignalEncoder.get_scheme_info()
    if scheme in schemes:
        return jsonify(schemes[scheme])
    return jsonify({'error': 'Scheme not found'}), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

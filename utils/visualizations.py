"""
Reusable visualization components for KSF dashboard
"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from typing import Dict, List

def create_pie_chart(data: Dict[str, int], title: str, colors: List[str] = None):
    """Create a pie chart from dictionary data."""
    
    labels = list(data.keys())
    values = list(data.values())
    
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.3,
        marker=dict(colors=colors) if colors else None
    )])
    
    fig.update_layout(
        title=title,
        showlegend=True,
        height=400
    )
    
    return fig

def create_bar_chart(data: Dict[str, int], title: str, color: str = None):
    """Create a horizontal bar chart from dictionary data."""
    
    df = pd.DataFrame({
        'Category': list(data.keys()),
        'Count': list(data.values())
    })
    
    # Sort by count descending
    df = df.sort_values('Count', ascending=True)
    
    fig = px.bar(
        df,
        y='Category',
        x='Count',
        orientation='h',
        title=title,
        color_discrete_sequence=[color] if color else None
    )
    
    fig.update_layout(height=max(300, len(data) * 40))
    
    return fig

def create_gauge_chart(value: int, title: str):
    """Create a gauge chart for health score."""
    
    # Determine color based on value
    if value >= 90:
        color = "green"
    elif value >= 75:
        color = "yellow"
    elif value >= 50:
        color = "orange"
    else:
        color = "red"
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text': title},
        gauge={
            'axis': {'range': [None, 100]},
            'bar': {'color': color},
            'steps': [
                {'range': [0, 50], 'color': "lightgray"},
                {'range': [50, 75], 'color': "gray"},
                {'range': [75, 100], 'color': "lightgreen"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    
    fig.update_layout(height=300)
    
    return fig

def create_reporter_chart(reporter_counts: Dict[str, int]):
    """Create a bar chart for issues by reporter."""
    
    df = pd.DataFrame({
        'Reporter': list(reporter_counts.keys()),
        'Issues': list(reporter_counts.values())
    })
    
    df = df.sort_values('Issues', ascending=False)
    
    fig = px.bar(
        df,
        x='Reporter',
        y='Issues',
        title='Issues Reported by Tester',
        color='Issues',
        color_continuous_scale='Blues'
    )
    
    fig.update_layout(height=400)
    
    return fig

def create_label_chart(label_counts: Dict[str, int], top_n: int = 10):
    """Create a bar chart for top N labels."""
    
    # Sort and get top N
    sorted_labels = sorted(label_counts.items(), key=lambda x: x[1], reverse=True)[:top_n]
    
    df = pd.DataFrame(sorted_labels, columns=['Label', 'Count'])
    df = df.sort_values('Count', ascending=True)
    
    fig = px.bar(
        df,
        y='Label',
        x='Count',
        orientation='h',
        title=f'Top {top_n} Issue Labels',
        color='Count',
        color_continuous_scale='Reds'
    )
    
    fig.update_layout(height=max(300, len(df) * 40))
    
    return fig


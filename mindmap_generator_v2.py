# mindmap_generator_v2.py
"""
Improved Mind Map Generation with Better Colors and Visibility
"""

import plotly.graph_objects as go
import google.generativeai as genai
import json
import streamlit as st
import math

def generate_mindmap_data(content, api_key):
    """Generate mind map data using Gemini AI"""
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        prompt = f"""
        Analyze the following content and create a mind map structure.
        Extract the main topic, key concepts, and sub-concepts.
        
        Return ONLY a valid JSON object in this exact format:
        {{
            "main_topic": "Main Topic Name",
            "branches": [
                {{
                    "name": "Branch 1",
                    "sub_concepts": ["Sub 1", "Sub 2", "Sub 3"]
                }},
                {{
                    "name": "Branch 2",
                    "sub_concepts": ["Sub 1", "Sub 2"]
                }}
            ]
        }}
        
        Limit to 5-7 main branches, each with 2-4 sub-concepts.
        
        Content:
        ---
        {content[:8000]}
        ---
        """
        
        response = model.generate_content(prompt)
        response_text = response.text.strip()
        
        # Clean up the response
        if "```json" in response_text:
            response_text = response_text.split("```json")[1].split("```")[0].strip()
        elif "```" in response_text:
            response_text = response_text.split("```")[1].split("```")[0].strip()
        
        mindmap_data = json.loads(response_text)
        return mindmap_data
    
    except Exception as e:
        st.error(f"Error generating mind map data: {e}")
        return None

def create_mindmap_visualization_v2(mindmap_data):
    """
    Create an improved mind map with better colors and text visibility
    """
    if not mindmap_data:
        return None
    
    # Color scheme with high contrast
    colors = {
        'main': '#1e40af',  # Dark blue
        'branch': ['#dc2626', '#ea580c', '#ca8a04', '#16a34a', '#0891b2', '#7c3aed', '#db2777'],
        'sub': ['#fca5a5', '#fdba74', '#fde047', '#86efac', '#67e8f9', '#c4b5fd', '#f9a8d4'],
        'text_main': '#ffffff',
        'text_branch': '#ffffff',
        'text_sub': '#000000',
        'edge': '#94a3b8'
    }
    
    # Prepare nodes and edges
    node_x = []
    node_y = []
    node_text = []
    node_size = []
    node_color = []
    node_line_color = []
    text_color = []
    
    edge_x = []
    edge_y = []
    
    # Center node (main topic)
    center_x, center_y = 0, 0
    node_x.append(center_x)
    node_y.append(center_y)
    node_text.append(f"<b>{mindmap_data['main_topic']}</b>")
    node_size.append(80)
    node_color.append(colors['main'])
    node_line_color.append('#ffffff')
    text_color.append(colors['text_main'])
    
    # Calculate positions for branches
    num_branches = len(mindmap_data['branches'])
    angle_step = 2 * math.pi / num_branches
    branch_radius = 3
    
    for i, branch in enumerate(mindmap_data['branches']):
        # Branch position
        angle = i * angle_step
        branch_x = center_x + branch_radius * math.cos(angle)
        branch_y = center_y + branch_radius * math.sin(angle)
        
        branch_color = colors['branch'][i % len(colors['branch'])]
        
        node_x.append(branch_x)
        node_y.append(branch_y)
        node_text.append(f"<b>{branch['name']}</b>")
        node_size.append(60)
        node_color.append(branch_color)
        node_line_color.append('#ffffff')
        text_color.append(colors['text_branch'])
        
        # Edge from center to branch
        edge_x.extend([center_x, branch_x, None])
        edge_y.extend([center_y, branch_y, None])
        
        # Sub-concepts
        num_subs = len(branch['sub_concepts'])
        sub_angle_step = math.pi / (num_subs + 1)
        sub_radius = 2
        
        sub_color = colors['sub'][i % len(colors['sub'])]
        
        for j, sub in enumerate(branch['sub_concepts']):
            sub_angle = angle + (j - num_subs/2) * sub_angle_step * 0.5
            sub_x = branch_x + sub_radius * math.cos(sub_angle)
            sub_y = branch_y + sub_radius * math.sin(sub_angle)
            
            node_x.append(sub_x)
            node_y.append(sub_y)
            node_text.append(sub)
            node_size.append(40)
            node_color.append(sub_color)
            node_line_color.append('#000000')
            text_color.append(colors['text_sub'])
            
            # Edge from branch to sub-concept
            edge_x.extend([branch_x, sub_x, None])
            edge_y.extend([branch_y, sub_y, None])
    
    # Create edges trace
    edge_trace = go.Scatter(
        x=edge_x, y=edge_y,
        line=dict(width=3, color=colors['edge']),
        hoverinfo='none',
        mode='lines'
    )
    
    # Create nodes trace
    node_trace = go.Scatter(
        x=node_x, y=node_y,
        mode='markers+text',
        hoverinfo='text',
        text=node_text,
        textposition="middle center",
        textfont=dict(
            size=12,
            family='Arial Black, sans-serif'
        ),
        marker=dict(
            size=node_size,
            color=node_color,
            line=dict(width=3, color=node_line_color)
        )
    )
    
    # Create figure
    fig = go.Figure(data=[edge_trace, node_trace],
                   layout=go.Layout(
                       title=dict(
                           text=f"<b>Mind Map: {mindmap_data['main_topic']}</b>",
                           font=dict(size=24, color='#1e293b'),
                           x=0.5,
                           xanchor='center'
                       ),
                       showlegend=False,
                       hovermode='closest',
                       margin=dict(b=20, l=20, r=20, t=60),
                       xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                       yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                       plot_bgcolor='#ffffff',
                       paper_bgcolor='#f8fafc',
                       height=800
                   ))
    
    return fig

# Alias for backward compatibility
create_mindmap_visualization = create_mindmap_visualization_v2

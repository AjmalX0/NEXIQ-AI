# mindmap_generator.py
"""
Mind Map Generation Module
Creates interactive mind maps from content using Plotly.
"""

import plotly.graph_objects as go
import google.generativeai as genai
import json
import streamlit as st

def generate_mindmap_data(content, api_key):
    """
    Use Gemini to extract key concepts and relationships from content.
    
    Args:
        content: The text content to analyze
        api_key: Google API key
        
    Returns:
        dict: Structured mind map data
    """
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
        
        # Clean up the response to extract JSON
        if "```json" in response_text:
            response_text = response_text.split("```json")[1].split("```")[0].strip()
        elif "```" in response_text:
            response_text = response_text.split("```")[1].split("```")[0].strip()
        
        mindmap_data = json.loads(response_text)
        return mindmap_data
    
    except Exception as e:
        st.error(f"Error generating mind map data: {e}")
        return None

def create_mindmap_visualization(mindmap_data):
    """
    Create an interactive mind map visualization using Plotly.
    
    Args:
        mindmap_data: Structured mind map data
        
    Returns:
        plotly.graph_objects.Figure: Interactive mind map
    """
    if not mindmap_data:
        return None
    
    # Prepare nodes and edges
    node_x = []
    node_y = []
    node_text = []
    node_size = []
    node_color = []
    
    edge_x = []
    edge_y = []
    
    # Center node (main topic)
    center_x, center_y = 0, 0
    node_x.append(center_x)
    node_y.append(center_y)
    node_text.append(mindmap_data['main_topic'])
    node_size.append(60)
    node_color.append('#FF6B6B')
    
    # Calculate positions for branches
    import math
    num_branches = len(mindmap_data['branches'])
    angle_step = 2 * math.pi / num_branches
    branch_radius = 2
    
    for i, branch in enumerate(mindmap_data['branches']):
        # Branch position
        angle = i * angle_step
        branch_x = center_x + branch_radius * math.cos(angle)
        branch_y = center_y + branch_radius * math.sin(angle)
        
        node_x.append(branch_x)
        node_y.append(branch_y)
        node_text.append(branch['name'])
        node_size.append(40)
        node_color.append('#4ECDC4')
        
        # Edge from center to branch
        edge_x.extend([center_x, branch_x, None])
        edge_y.extend([center_y, branch_y, None])
        
        # Sub-concepts
        num_subs = len(branch['sub_concepts'])
        sub_angle_step = math.pi / (num_subs + 1)
        sub_radius = 1.5
        
        for j, sub in enumerate(branch['sub_concepts']):
            sub_angle = angle + (j - num_subs/2) * sub_angle_step * 0.5
            sub_x = branch_x + sub_radius * math.cos(sub_angle)
            sub_y = branch_y + sub_radius * math.sin(sub_angle)
            
            node_x.append(sub_x)
            node_y.append(sub_y)
            node_text.append(sub)
            node_size.append(25)
            node_color.append('#95E1D3')
            
            # Edge from branch to sub-concept
            edge_x.extend([branch_x, sub_x, None])
            edge_y.extend([branch_y, sub_y, None])
    
    # Create edges trace
    edge_trace = go.Scatter(
        x=edge_x, y=edge_y,
        line=dict(width=2, color='#888'),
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
        textfont=dict(size=10, color='white', family='Arial Black'),
        marker=dict(
            size=node_size,
            color=node_color,
            line=dict(width=2, color='white')
        )
    )
    
    # Create figure
    fig = go.Figure(data=[edge_trace, node_trace],
                   layout=go.Layout(
                       title=dict(
                           text=f"Mind Map: {mindmap_data['main_topic']}",
                           font=dict(size=20)
                       ),
                       showlegend=False,
                       hovermode='closest',
                       margin=dict(b=0, l=0, r=0, t=40),
                       xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                       yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                       plot_bgcolor='#F7F7F7',
                       height=700
                   ))
    
    return fig

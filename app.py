import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.title("Gradient and Steepest Ascent Visualization")

st.write("""
This interactive app visualizes a function of two variables,
its contour plot, and the gradient direction.
""")

def f(x, y):
    return x**2 + y**2

x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(x, y)
Z = f(X, Y)

px = st.slider("Select x value", -4.0, 4.0, 1.0)
py = st.slider("Select y value", -4.0, 4.0, 1.0)

grad_x = 2 * px
grad_y = 2 * py

surface = go.Surface(x=X, y=Y, z=Z, colorscale='Viridis')

point = go.Scatter3d(
    x=[px], y=[py], z=[f(px, py)],
    mode='markers',
    marker=dict(size=6, color='red')
)

fig = go.Figure(data=[surface, point])
fig.update_layout(title="3D Surface Plot of f(x, y) = x² + y²")

st.plotly_chart(fig)

contour = go.Figure(
    data=go.Contour(x=x, y=y, z=Z, contours_coloring='lines')
)

contour.add_trace(
    go.Scatter(
        x=[px, px + grad_x],
        y=[py, py + grad_y],
        mode="lines+markers",
        line=dict(color="red"),
        name="Gradient Direction"
    )
)

contour.update_layout(title="Contour Plot with Gradient Direction")
st.plotly_chart(contour)

st.write(f"""
Gradient at ({px}, {py}) = ({grad_x}, {grad_y})

This direction represents the steepest ascent.
""")

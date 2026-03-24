"""
=================
Annotating a plot
=================

This example shows how to annotate a plot with an arrow pointing to provided
coordinates. We modify the defaults of the arrow, to "shrink" it.

For a complete overview of the annotation capabilities, also see the
:ref:`annotation tutorial<annotations>`.

.. redirect-from:: /gallery/pyplots/annotation_basic
"""
import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots()

# Generate data
t = np.arange(0.0, 5.0, 0.01)
s = np.cos(2 * np.pi * t)

# Plot data
line, = ax.plot(t, s, lw=2)

# Add annotation
ax.annotate(
    'Local maximum',
    xy=(2, 1),
    xytext=(3, 1.5),
    arrowprops=dict(facecolor='black', shrink=0.05),
)

# Improve readability
ax.set(
    title="Annotation Example",
    xlabel="Time",
    ylabel="Amplitude"
)
ax.set_ylim(-2, 2)
ax.grid(True)

plt.show()

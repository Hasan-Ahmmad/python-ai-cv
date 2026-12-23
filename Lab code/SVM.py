
# IMPORT LIBRARIES
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.svm import SVC


# 1. DEFINE FUNCTION TO PLOT SVM

def plot_svc(model, X, y, ax):

    # PLOT DATA POINTS
    ax.scatter(
        X[:, 0],
        X[:, 1],
        c=y,
        s=40,
        cmap='winter'
    )

    # CREATE MESH GRID
    xx, yy = np.meshgrid(
        np.linspace(*ax.get_xlim(), 100),
        np.linspace(*ax.get_ylim(), 100)
    )

    # CALCULATE DECISION FUNCTION
    Z = model.decision_function(
        np.c_[xx.ravel(), yy.ravel()]
    )

    # PLOT DECISION BOUNDARY AND MARGINS
    ax.contour(
        xx,
        yy,
        Z.reshape(xx.shape),
        levels=[-1, 0, 1],
        colors='k',
        linestyles=['--', '-', '--']
    )

    # IDENTIFY SUPPORT VECTORS
    sv = model.support_vectors_

    # HIGHLIGHT SUPPORT VECTORS
    ax.scatter(
        sv[:, 0],
        sv[:, 1],
        s=200,
        facecolors='none',
        edgecolors='k'
    )


# 2. GENERATE DATASET

X, y = make_blobs(
    n_samples=50,
    centers=2,
    random_state=0,
    cluster_std=0.60
)


# 3. CREATE AND TRAIN SVM MODEL

model = SVC(
    kernel='linear',
    C=1
)

model.fit(X, y)


# 4. VISUALIZE SVM MODEL

plot_svc(model, X, y, plt.gca())

plt.show()

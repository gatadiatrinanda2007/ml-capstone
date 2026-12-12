# Laboratory Exercises

Five short notebooks, one for each topic covered in class. Every notebook is executed and shows its results.

| Notebook | Topic | Data | What it demonstrates |
|---|---|---|---|
| `lab01_svm.ipynb` | Support Vector Machines | make_moons, breast cancer (built into scikit-learn) | Linear vs polynomial vs RBF kernels; the effect of `C` on accuracy and number of support vectors |
| `lab02_clustering.ipynb` | Clustering | make_blobs, make_moons | K-Means vs Hierarchical vs DBSCAN scored with Adjusted Rand Index; elbow and silhouette |
| `lab03_pca.ipynb` | PCA | wine (built into scikit-learn) | Scree plot, 2D projection, accuracy vs number of components, component loadings |
| `lab04_neural_networks.ipynb` | Neural networks | XOR, digits (built into scikit-learn) | Perceptron fails on XOR, hidden layer fixes it; activation functions compared |
| `lab05_nlp.ipynb` | NLP | synthetic review corpus (generated in the notebook) | Bag-of-words vs TF-IDF, Naive Bayes vs Logistic Regression, most informative words |

## Notes
- No downloads are needed; everything runs offline after `pip install -r ../requirements.txt`.
- The NLP corpus is **synthetic** (generated from templates) so that the notebook is self-contained. Its scores are illustrative only.
- These notebooks cover the class topics. If your instructor gave specific lab questions, add those notebooks to this folder and list them in the table above.

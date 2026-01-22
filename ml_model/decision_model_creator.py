import numpy as np
import csv

# -----------------------------
# Helper functions
# -----------------------------
def gini_impurity(y):
    """Calculate the Gini impurity for labels y."""
    classes, counts = np.unique(y, return_counts=True)
    probs = counts / counts.sum()
    return 1 - np.sum(probs ** 2)

def best_split(X, y):
    """Find the best feature and threshold to split on."""
    m, n = X.shape
    if m <= 1:
        return None, None

    parent_impurity = gini_impurity(y)
    best_gain = 0
    best_feat, best_thresh = None, None

    for feature in range(n):
        thresholds, classes = zip(*sorted(zip(X[:, feature], y)))
        thresholds = np.array(thresholds)
        classes = np.array(classes)

        left_counts = []
        right_counts = classes.tolist()

        for i in range(1, m):
            left_counts = classes[:i]
            right_counts = classes[i:]

            if thresholds[i] == thresholds[i - 1]:
                continue

            gini_left = gini_impurity(left_counts)
            gini_right = gini_impurity(right_counts)
            w_left = len(left_counts) / m
            w_right = len(right_counts) / m

            gain = parent_impurity - (w_left * gini_left + w_right * gini_right)

            if gain > best_gain:
                best_gain = gain
                best_feat = feature
                best_thresh = (thresholds[i] + thresholds[i - 1]) / 2

    return best_feat, best_thresh

# -----------------------------
# Decision Tree Node
# -----------------------------
class Node:
    def __init__(self, feature=None, threshold=None, left=None, right=None, *, value=None):
        self.feature = feature
        self.threshold = threshold
        self.left = left
        self.right = right
        self.value = value

    def is_leaf(self):
        return self.value is not None

# -----------------------------
# Decision Tree Classifier
# -----------------------------
class DecisionTree:
    def __init__(self, max_depth=None):
        self.max_depth = max_depth
        self.root = None

    def fit(self, X, y):
        self.root = self._grow_tree(X, y)

    def _grow_tree(self, X, y, depth=0):
        classes, counts = np.unique(y, return_counts=True)
        value = classes[np.argmax(counts)]

        # stopping criteria
        if len(classes) == 1 or (self.max_depth is not None and depth >= self.max_depth):
            return Node(value=value)

        feat, thresh = best_split(X, y)
        if feat is None:
            return Node(value=value)

        left_idx = X[:, feat] <= thresh
        right_idx = X[:, feat] > thresh

        left = self._grow_tree(X[left_idx], y[left_idx], depth + 1)
        right = self._grow_tree(X[right_idx], y[right_idx], depth + 1)
        return Node(feature=feat, threshold=thresh, left=left, right=right)

    def predict_one(self, x):
        node = self.root
        while not node.is_leaf():
            if x[node.feature] <= node.threshold:
                node = node.left
            else:
                node = node.right
        return node.value

    def predict(self, X):
        return np.array([self.predict_one(x) for x in X])

# -----------------------------
# Example Usage
# -----------------------------
if __name__ == "__main__":
    # Example dataset: [feature1, feature2], label
    X = np.array([
        [2.7, 2.5],
        [1.3, 3.5],
        [3.1, 1.3],
        [3.8, 2.8],
        [3.5, 0.8],
        [2.0, 2.0],
    ])
    y = np.array([0, 2, 1, 1, 2, 0])

    clf = DecisionTree(max_depth=3)
    clf.fit(X, y)
    preds = clf.predict(X)

    print("Predictions:", preds)
    print("Accuracy:", np.mean(preds == y))

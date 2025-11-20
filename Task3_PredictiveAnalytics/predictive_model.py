"""predictive_model.py
Simple script to preprocess Breast Cancer dataset (example) and train a RandomForest classifier.
Saves model metrics to model_metrics.json and a matplotlib plot to screenshots/model_results.png (placeholder).
"""
import json
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, classification_report
from matplotlib import pyplot as plt



def load_data(path='dataset.csv'):
	return pd.read_csv(path)



def preprocess(df: pd.DataFrame):
	# Example preprocessing: drop NaNs, encode labels if needed
	df = df.dropna()
	# For demonstration assume target column name is 'diagnosis' and needs mapping
	if 'diagnosis' in df.columns:
		df['diagnosis'] = df['diagnosis'].map({'M': 1, 'B': 0})
	X = df.drop(columns=['diagnosis']) if 'diagnosis' in df.columns else df.iloc[:, 1:]
	y = df['diagnosis'] if 'diagnosis' in df.columns else None
	return X, y



def train_and_evaluate(X, y):
	X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
	clf = RandomForestClassifier(n_estimators=100, random_state=42)
	clf.fit(X_train, y_train)
	preds = clf.predict(X_test)
	acc = accuracy_score(y_test, preds)
	f1 = f1_score(y_test, preds, average='weighted')
	report = classification_report(y_test, preds, output_dict=True)
	return {'accuracy': acc, 'f1_weighted': f1, 'report': report}
if __name__ == '__main__':
	os.makedirs('Task3_PredictiveAnalytics/screenshots', exist_ok=True)
	df = load_data('Task3_PredictiveAnalytics/dataset.csv')
	X, y = preprocess(df)
	metrics = train_and_evaluate(X, y)

	with open('Task3_PredictiveAnalytics/model_metrics.json', 'w') as f:
		json.dump(metrics, f, indent=2)

	print('Metrics saved to Task3_PredictiveAnalytics/model_metrics.json')
	# Placeholder: save a simple text-based plot image if needed
	plt.text(0.1, 0.5, f"Acc: {metrics['accuracy']:.3f}\nF1: {metrics['f1_weighted']:.3f}")
print('Metrics saved to Task3_PredictiveAnalytics/model_metrics.json')
# Placeholder: save a simple text-based plot image if needed
plt.text(0.1, 0.5, f"Acc: {metrics['accuracy']:.3f}\nF1: {metrics['f1_weighted']:.3f}")
plt.axis('off')
plt.savefig('Task3_PredictiveAnalytics/screenshots/model_results.png', bbox_inches='tight')
print('Placeholder plot saved to Task3_PredictiveAnalytics/screenshots/model_results.png')
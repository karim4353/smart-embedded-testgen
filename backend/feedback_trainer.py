# Lightweight feedback learner placeholder
from sklearn.linear_model import LogisticRegression
import json
MODEL_PATH = 'out/feedback_model.json'

def train_from_results(results):
    # naive: count passes/fails and dump stats to out/
    stats = {'total': len(results), 'passes': sum(1 for r in results if r.get('status')=='pass')}
    # pretend to train a model
    with open(MODEL_PATH, 'w', encoding='utf-8') as f:
        json.dump({'stats': stats}, f)
    return stats

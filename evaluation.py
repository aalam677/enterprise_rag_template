from ragas import evaluate

def run_evaluation(dataset):

    results = evaluate(dataset)

    print(results)

    return results
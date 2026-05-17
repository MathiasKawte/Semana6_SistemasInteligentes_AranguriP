from lab6_intelligent_search.bayesian.disease_network import inference


def predict_disease():
    result = inference.query(
        variables=['Disease'],
        evidence={'Fever': 1}
    )

    return str(result)
from lab6_intelligent_search.bayesian.disease_network import inference


def test_bayesian_inference():
    result = inference.query(
        variables=['Disease'],
        evidence={'Fever': 1}
    )

    assert result is not None
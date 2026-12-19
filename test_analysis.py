from src import generate_sample_data, kpis


def test_generated_data_produces_kpis():
    df = kpis.prepare(generate_sample_data.generate(800))
    overall = kpis.overall_kpis(df)
    assert overall["encounters"] > 800
    assert 0 < overall["occupancy_pct"] < 150
    assert not kpis.department_kpis(df).empty

import pandas as pd

from src.retention import compute_conversion_latency


def test_conversion_latency_excludes_missing_values():
    frame = pd.DataFrame({"FirstPurchaseDaysAfterInstall": [0, 2, None, 10]})
    stats = compute_conversion_latency(frame)
    assert stats["count"] == 3
    assert stats["min"] == 0
    assert stats["50%"] == 2
    assert stats["max"] == 10

import sys

import pandas as pd


def test_virtual_environment():
    assert sys.prefix != sys.base_prefix


def test_package_import():
    import incidentlens

    assert incidentlens.__name__ == "incidentlens"


def test_parquet_roundtrip(tmp_path):
    df = pd.DataFrame(
        {
            "block_id": ["blk_101", "blk_101", "blk_102"],
            "event_id": [3, 1, 2],
            "label": [0, 0, 1],
        }
    )

    path = tmp_path / "sample.parquet"

    df.to_parquet(path, engine="pyarrow", index=False)

    result = pd.read_parquet(path, engine="pyarrow")

    pd.testing.assert_frame_equal(df, result)

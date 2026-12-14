"""Kiểm 2 luật nhánh B bằng lỗi cấy trên dữ liệu tổng hợp. Chạy: python tests/test_rules_b.py"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import fusion_checks_l2 as fc  # noqa: E402


def make_ctx(counts, heights=None):
    """Track 1 có số điểm và chiều cao theo từng frame; track 2-4 là xe bình thường cao 1,5 m."""
    tracks, clouds = {}, {}
    for tid in (1, 2, 3, 4):
        tracks[tid] = [{"frame": f, "cls": "Car", "x": 10.0 * tid, "y": 0.0, "z": -1.0, "l": 4.5, "w": 1.8,
                        "h": heights[f] if heights and tid == 1 else 1.5, "yaw": 0.0} for f in range(len(counts))]
    for f, count in enumerate(counts):
        clouds[f] = np.array([[10.0, 0.0, -1.0]] * count + [[10.0 * t, 0.0, -1.0] for t in (2, 3, 4) for _ in range(300)])
    return {"seq": "s", "dir": Path("."), "tracks": tracks, "clouds": clouds, "th": dict(fc.DEFAULTS)}


def spans(flags):
    return [(f["track_id"], f["frame_from"], f["frame_to"]) for f in flags]


def test_point_drop():
    assert spans(fc.point_drop(make_ctx([300] * 10))) == []
    assert spans(fc.point_drop(make_ctx([300] * 5 + [60] * 5))) == [(1, 5, 9)]
    assert spans(fc.point_drop(make_ctx([300] * 4 + [60] * 3 + [300] * 3))) == [(1, 4, 6)]
    assert spans(fc.point_drop(make_ctx([300] * 5 + [60] + [300] * 4))) == []  # che khuất thoáng qua
    assert spans(fc.point_drop(make_ctx([600, 540, 480, 430, 390, 350, 310, 280, 250, 220]))) == []  # xe đi xa dần
    assert spans(fc.point_drop(make_ctx([0] * 10))) == []  # để no_support bắt


def test_height_outlier():
    n = [300] * 10
    assert spans(fc.height_outlier(make_ctx(n))) == []
    assert spans(fc.height_outlier(make_ctx(n, [1.7] * 10))) == []
    assert spans(fc.height_outlier(make_ctx(n, [2.0] * 10))) == [(1, 0, 9)]
    assert spans(fc.height_outlier(make_ctx(n, [1.5] * 6 + [1.22] * 4))) == [(1, 6, 9)]


if __name__ == "__main__":
    test_point_drop()
    test_height_outlier()
    print("OK")

import cv2

from core.change_detection import detect_change


def run_pipeline(before_path, after_path):

    before = cv2.imread(before_path)
    after = cv2.imread(after_path)

    if before is None:
        raise ValueError("Could not read before image.")

    if after is None:
        raise ValueError("Could not read after image.")

    change_mask = detect_change(
        before,
        after
    )

    return {
        "before": before,
        "after": after,
        "change_mask": change_mask
    }
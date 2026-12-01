import cv2
import numpy as np


def detect_change(before_image, after_image):
    """
    Compare two images and generate a binary change mask.
    """

    # Make sure both images have the same dimensions
    after_image = cv2.resize(
        after_image,
        (before_image.shape[1], before_image.shape[0])
    )

    # Calculate absolute pixel difference
    difference = cv2.absdiff(
        before_image,
        after_image
    )

    # Convert to grayscale
    gray_difference = cv2.cvtColor(
        difference,
        cv2.COLOR_BGR2GRAY
    )

    # Threshold
    _, change_mask = cv2.threshold(
        gray_difference,
        30,
        255,
        cv2.THRESH_BINARY
    )

    # Remove small noise
    kernel = np.ones((5, 5), np.uint8)

    change_mask = cv2.morphologyEx(
        change_mask,
        cv2.MORPH_OPEN,
        kernel
    )

    change_mask = cv2.morphologyEx(
        change_mask,
        cv2.MORPH_CLOSE,
        kernel
    )

    return change_mask
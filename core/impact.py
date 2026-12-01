import cv2


def extract_regions(change_mask, min_area=500):

    contours, _ = cv2.findContours(
        change_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    regions = []

    for contour in contours:

        area = cv2.contourArea(contour)

        if area < min_area:
            continue

        x, y, width, height = cv2.boundingRect(
            contour
        )

        regions.append({
            "area_pixels": area,
            "x": x,
            "y": y,
            "width": width,
            "height": height
        })

    regions.sort(
        key=lambda region: region["area_pixels"],
        reverse=True
    )

    return regions


def calculate_impact(change_mask, regions):

    total_pixels = (
        change_mask.shape[0]
        * change_mask.shape[1]
    )

    changed_pixels = cv2.countNonZero(
        change_mask
    )

    change_ratio = (
        changed_pixels / total_pixels
    )

    if change_ratio < 0.02:

        severity = "LOW"

    elif change_ratio < 0.10:

        severity = "MEDIUM"

    else:

        severity = "HIGH"


    if len(regions) == 0:

        confidence = 0.0

    else:

        largest_region = (
            regions[0]["area_pixels"]
        )

        confidence = min(
            largest_region / max(
                changed_pixels,
                1
            ),
            1.0
        )


    return {
        "changed_pixels": changed_pixels,
        "change_ratio": change_ratio,
        "severity": severity,
        "confidence": confidence
    }
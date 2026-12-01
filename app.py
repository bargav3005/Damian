import streamlit as st
import cv2
import numpy as np

from core.change_detection import detect_change
from core.impact import extract_regions, calculate_impact


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="TerraGuard AI",
    page_icon="🌍",
    layout="wide"
)


# ============================================================
# HEADER
# ============================================================

st.title("🌍 TerraGuard AI")

st.subheader("Earth Intelligence & Change Detection")

st.write(
    "Detect significant surface changes between "
    "two satellite observations."
)


# ============================================================
# IMAGE UPLOAD
# ============================================================

col1, col2 = st.columns(2)

with col1:

    before_file = st.file_uploader(
        "Upload BEFORE image",
        type=["jpg", "jpeg", "png"]
    )

with col2:

    after_file = st.file_uploader(
        "Upload AFTER image",
        type=["jpg", "jpeg", "png"]
    )


# ============================================================
# PROCESS UPLOADED IMAGES
# ============================================================

if before_file and after_file:

    # --------------------------------------------------------
    # Convert uploaded files to OpenCV images
    # --------------------------------------------------------

    before_bytes = np.asarray(
        bytearray(before_file.read()),
        dtype=np.uint8
    )

    after_bytes = np.asarray(
        bytearray(after_file.read()),
        dtype=np.uint8
    )


    before = cv2.imdecode(
        before_bytes,
        cv2.IMREAD_COLOR
    )

    after = cv2.imdecode(
        after_bytes,
        cv2.IMREAD_COLOR
    )


    # --------------------------------------------------------
    # Check whether images were loaded successfully
    # --------------------------------------------------------

    if before is None:

        st.error(
            "Could not read the BEFORE image."
        )

        st.stop()


    if after is None:

        st.error(
            "Could not read the AFTER image."
        )

        st.stop()


    # ========================================================
    # DISPLAY INPUT IMAGES
    # ========================================================

    st.subheader("Input Images")

    col1, col2 = st.columns(2)

    with col1:

        st.image(
            cv2.cvtColor(
                before,
                cv2.COLOR_BGR2RGB
            ),
            caption="Before",
            use_container_width=True
        )

    with col2:

        st.image(
            cv2.cvtColor(
                after,
                cv2.COLOR_BGR2RGB
            ),
            caption="After",
            use_container_width=True
        )


    # ========================================================
    # ANALYZE BUTTON
    # ========================================================

    if st.button(
        "🔍 Analyze Change",
        type="primary"
    ):


        # ====================================================
        # STEP 1 — CHANGE DETECTION
        # ====================================================

        with st.spinner(
            "Analyzing satellite images..."
        ):

            change_mask = detect_change(
                before,
                after
            )


        # ====================================================
        # STEP 2 — REGION EXTRACTION
        # ====================================================

        regions = extract_regions(
            change_mask
        )


        # ====================================================
        # STEP 3 — IMPACT ASSESSMENT
        # ====================================================

        impact = calculate_impact(
            change_mask,
            regions
        )


        # ====================================================
        # DETECTED REGIONS
        # ====================================================

        st.subheader(
            "📍 Detected Regions"
        )

        st.write(
            f"Significant changed regions detected: "
            f"**{len(regions)}**"
        )


        if len(regions) == 0:

            st.info(
                "No significant changed regions detected."
            )

        else:

            for i, region in enumerate(
                regions[:10],
                start=1
            ):

                st.write(
                    f"**Region {i}:** "
                    f"{region['area_pixels']:,.0f} pixels"
                )


        # ====================================================
        # IMPACT ASSESSMENT
        # ====================================================

        st.subheader(
            "📊 Impact Assessment"
        )


        metric1, metric2, metric3 = st.columns(3)


        with metric1:

            st.metric(
                "Changed Pixels",
                f"{impact['changed_pixels']:,}"
            )


        with metric2:

            st.metric(
                "Severity",
                impact["severity"]
            )


        with metric3:

            st.metric(
                "Confidence",
                f"{impact['confidence'] * 100:.1f}%"
            )


        # ====================================================
        # CHANGE RATIO
        # ====================================================

        st.write(
            f"Detected change covers approximately "
            f"**{impact['change_ratio'] * 100:.2f}%** "
            f"of the analyzed image."
        )


        # ====================================================
        # CHANGE MASK
        # ====================================================

        st.subheader(
            "🛰️ Detected Change"
        )

        st.image(
            change_mask,
            caption="Change Mask",
            use_container_width=True
        )


        # ====================================================
        # BASIC INTERPRETATION
        # ====================================================

        st.subheader(
            "🤖 TerraGuard Assessment"
        )


        if impact["severity"] == "HIGH":

            st.warning(
                "Significant surface change detected. "
                "Human verification is recommended."
            )

        elif impact["severity"] == "MEDIUM":

            st.info(
                "Moderate surface change detected. "
                "Further investigation may be required."
            )

        else:

            st.success(
                "Limited surface change detected."
            )


        # ====================================================
        # PROTOTYPE DISCLAIMER
        # ====================================================

        st.caption(
            "Prototype note: severity and confidence are "
            "heuristic indicators based on image differences. "
            "They are not validated satellite-derived "
            "measurements."
        )
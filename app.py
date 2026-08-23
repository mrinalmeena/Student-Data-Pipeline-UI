import streamlit as st
import pandas as pd

from data_cleaner import clean_student_data


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Student Data Pipeline",
    layout="wide"
)


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("Student Data Pipeline & UI")

st.write(
    "Upload a raw student CSV to clean, filter, "
    "shortlist and export student data."
)


# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Student CSV",
    type=["csv"]
)


# --------------------------------------------------
# MAIN APPLICATION
# --------------------------------------------------

if uploaded_file is not None:

    raw_df = pd.read_csv(uploaded_file)

    st.success(
        f"Successfully uploaded {len(raw_df)} records."
    )

    try:

        # --------------------------------------------------
        # DATA CLEANING
        # --------------------------------------------------

        cleaned_df, stats = clean_student_data(raw_df)

        st.success(
            f"Data cleaning completed successfully. "
            f"{len(cleaned_df)} clean records available."
        )


        # --------------------------------------------------
        # CLEANING SUMMARY
        # --------------------------------------------------

        st.subheader("Cleaning Summary")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Original Records",
                stats["original_records"]
            )

        with col2:
            st.metric(
                "Clean Records",
                stats["clean_records"]
            )

        with col3:
            st.metric(
                "Duplicates Removed",
                stats["duplicates_removed"]
            )

        with col4:
            st.metric(
                "Totals Recalculated",
                stats["totals_recalculated"]
            )


        # --------------------------------------------------
        # MINIMUM TOTAL FILTER
        # --------------------------------------------------

        st.subheader("Shortlist Filter")

        max_total = int(cleaned_df["Total"].max())

        min_total = st.number_input(
            "Minimum Total Score",
            min_value=0,
            max_value=max_total,
            value=0,
            step=1
        )


        # --------------------------------------------------
        # STUDENT STATUS MANAGEMENT
        # --------------------------------------------------

        st.subheader("Student Status")

        st.write(
            "Change a student's status to Debarred "
            "to exclude them from the shortlist."
        )

        edited_df = st.data_editor(
            cleaned_df,
            column_config={
                "Status": st.column_config.SelectboxColumn(
                    "Status",
                    options=["Active", "Debarred"],
                    required=True
                )
            },
            disabled=[
                "Name",
                "Gender",
                "Grade",
                "Math",
                "Science",
                "English",
                "Total"
            ],
            hide_index=True,
            use_container_width=True,
            key="student_status_editor"
        )


        # --------------------------------------------------
        # CREATE LIVE SHORTLIST
        # --------------------------------------------------

        shortlist = edited_df[
            (edited_df["Total"] >= min_total) &
            (edited_df["Status"] == "Active")
        ].copy()


        # --------------------------------------------------
        # SHORTLIST STATISTICS
        # --------------------------------------------------

        st.subheader("Live Shortlist")

        matched_count = len(shortlist)

        if matched_count > 0:
            average_total = shortlist["Total"].mean()
        else:
            average_total = 0


        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Matched Students",
                matched_count
            )

        with col2:
            st.metric(
                "Average Total",
                f"{average_total:.2f}"
            )


        # --------------------------------------------------
        # DISPLAY LIVE SHORTLIST
        # --------------------------------------------------

        st.dataframe(
            shortlist,
            use_container_width=True,
            hide_index=True
        )


        # --------------------------------------------------
        # PREPARE EXPORT DATA
        # --------------------------------------------------

        active_students = edited_df[
            edited_df["Status"] == "Active"
        ].copy()

        debarred_students = edited_df[
            edited_df["Status"] == "Debarred"
        ].copy()


        # --------------------------------------------------
        # EXPORT DATA
        # --------------------------------------------------

        st.subheader("Export Data")

        export_col1, export_col2, export_col3 = st.columns(3)


        # Active Students
        with export_col1:

            active_csv = active_students.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="Download Active Students",
                data=active_csv,
                file_name="active_students.csv",
                mime="text/csv"
            )


        # Debarred Students
        with export_col2:

            debarred_csv = debarred_students.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="Download Debarred Students",
                data=debarred_csv,
                file_name="debarred_students.csv",
                mime="text/csv"
            )


        # Final Shortlist
        with export_col3:

            shortlist_csv = shortlist.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="Download Final Shortlist",
                data=shortlist_csv,
                file_name="student_shortlist.csv",
                mime="text/csv"
            )


    # --------------------------------------------------
    # ERROR HANDLING
    # --------------------------------------------------

    except Exception as e:

        st.error(
            f"Error while processing the dataset: {e}"
        )
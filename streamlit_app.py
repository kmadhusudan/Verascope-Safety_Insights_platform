
import hashlib

import pandas as pd
import requests
import streamlit as st


# --------------------------------------------------
# Configuration
# --------------------------------------------------

API_BASE_URL = "http://127.0.0.1:8000"
REQUEST_TIMEOUT = 60
ANALYSIS_TIMEOUT = 300

st.set_page_config(
    page_title="Safety Insights Factory",
    page_icon="🛡️",
    layout="wide"
)


# --------------------------------------------------
# Helper functions
# --------------------------------------------------

def get_error_message(response):
    """Extract a readable error message from FastAPI."""
    try:
        error_data = response.json()
        return error_data.get("detail", error_data)
    except ValueError:
        return response.text


def clear_previous_results():
    """Clear old analysis and chat when a new file is selected."""
    st.session_state.pop("analysis", None)
    st.session_state.pop("data_quality_report", None)
    st.session_state.pop("qa_messages", None)


def display_dataframe(data):
    """Convert API data into a Streamlit dataframe."""
    return pd.DataFrame(data if data is not None else [])


# --------------------------------------------------
# Title
# --------------------------------------------------

st.title("🛡️ Safety Insights Factory")

st.write(
    "Upload a Trust & Safety feedback CSV "
    "to analyze safety issues and trends."
)


# --------------------------------------------------
# File upload
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload CSV file",
    type=["csv"]
)


# Clear stale results if a different file is selected
if uploaded_file is not None:

    file_bytes = uploaded_file.getvalue()

    file_signature = hashlib.sha256(
        uploaded_file.name.encode("utf-8") + file_bytes
    ).hexdigest()

    previous_signature = st.session_state.get("file_signature")

    if previous_signature != file_signature:
        clear_previous_results()
        st.session_state["file_signature"] = file_signature

    st.success(f"File selected: {uploaded_file.name}")

    # --------------------------------------------------
    # Upload and Analyze
    # --------------------------------------------------

    if st.button("Analyze", type="primary"):

        clear_previous_results()

        files = {
            "file": (
                uploaded_file.name,
                file_bytes,
                "text/csv"
            )
        }

        try:
            with st.status(
                "Processing your dataset...",
                expanded=True
            ) as status:

                # --------------------------------------
                # Step 1: Upload and validate dataset
                # --------------------------------------

                st.write("Step 1: Uploading and validating dataset...")

                upload_response = requests.post(
                    f"{API_BASE_URL}/datasets/upload",
                    files=files,
                    timeout=REQUEST_TIMEOUT
                )

                if upload_response.status_code != 200:

                    status.update(
                        label="Dataset validation failed",
                        state="error"
                    )

                    st.error(
                        get_error_message(upload_response)
                    )

                    st.stop()

                upload_result = upload_response.json()

                st.session_state["data_quality_report"] = (
                    upload_result.get("data_quality_report", {})
                )

                st.write("Dataset validation completed successfully.")

                # --------------------------------------
                # Step 2: Run analysis
                # --------------------------------------

                st.write("Step 2: Running AI classification and analysis...")

                analysis_response = requests.post(
                    f"{API_BASE_URL}/analysis/run",
                    timeout=ANALYSIS_TIMEOUT
                )

                if analysis_response.status_code != 200:

                    status.update(
                        label="Analysis failed",
                        state="error"
                    )

                    st.error(
                        get_error_message(analysis_response)
                    )

                    st.stop()

                analysis_result = analysis_response.json()

                st.session_state["analysis"] = analysis_result

                status.update(
                    label="Analysis completed successfully",
                    state="complete"
                )

            st.success("Your Safety Insights analysis is ready!")

        except requests.exceptions.Timeout:
            st.error(
                "The request timed out. Please check whether "
                "the backend is still processing the dataset."
            )

        except requests.exceptions.ConnectionError:
            st.error(
                "Could not connect to the FastAPI backend. "
                "Please make sure the API server is running."
            )

        except requests.exceptions.RequestException as exc:
            st.error(f"API request failed: {str(exc)}")

        except Exception as exc:
            st.error(f"Unexpected error: {str(exc)}")


# --------------------------------------------------
# Data Quality Report
# --------------------------------------------------

if "data_quality_report" in st.session_state:

    with st.expander("View Data Quality Validation Report"):

        st.json(st.session_state["data_quality_report"])


# --------------------------------------------------
# Display Analysis Dashboard
# --------------------------------------------------

if "analysis" in st.session_state:

    analysis = st.session_state["analysis"]

    # --------------------------------------------------
    # Overview
    # --------------------------------------------------

    st.subheader("Overview")

    summary = analysis["summary"]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Feedback",
            summary["total_feedback"]
        )

    with col2:
        st.metric(
            "Classified Feedback",
            summary["classified_feedback"]
        )

    with col3:
        st.metric(
            "Safety Feedback",
            summary["safety_feedback"]
        )

    # --------------------------------------------------
    # Safety Themes
    # --------------------------------------------------

    st.subheader("Safety Themes")

    themes_df = display_dataframe(
        analysis["themes"]
    )

    st.dataframe(
        themes_df,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------
    # Monthly Analysis
    # --------------------------------------------------

    st.subheader("📅 Monthly Analysis")

    monthly_themes_df = display_dataframe(
        analysis["monthly"]["themes"]
    )

    monthly_products_df = display_dataframe(
        analysis["monthly"]["products"]
    )

    monthly_features_df = display_dataframe(
        analysis["monthly"]["features"]
    )

    # --------------------------------------------------
    # Month Selector
    # --------------------------------------------------

    if not monthly_themes_df.empty:

        months = sorted(
            monthly_themes_df["Year_Month"].dropna().unique()
        )

        selected_month = st.selectbox(
            "Select Month",
            ["All Months"] + list(months)
        )

        # ----------------------------------------------
        # Filter Monthly Data
        # ----------------------------------------------

        if selected_month == "All Months":

            filtered_themes_df = monthly_themes_df
            filtered_products_df = monthly_products_df
            filtered_features_df = monthly_features_df

        else:

            filtered_themes_df = monthly_themes_df[
                monthly_themes_df["Year_Month"] == selected_month
            ]

            filtered_products_df = monthly_products_df[
                monthly_products_df["Year_Month"] == selected_month
            ]

            filtered_features_df = monthly_features_df[
                monthly_features_df["Year_Month"] == selected_month
            ]

        # ----------------------------------------------
        # Monthly Tabs
        # ----------------------------------------------

        tab1, tab2, tab3 = st.tabs([
            "Themes",
            "Product + Theme",
            "Product + Feature + Theme"
        ])

        with tab1:

            st.dataframe(
                filtered_themes_df,
                use_container_width=True,
                hide_index=True
            )

        with tab2:

            st.dataframe(
                filtered_products_df,
                use_container_width=True,
                hide_index=True
            )

        with tab3:

            st.dataframe(
                filtered_features_df,
                use_container_width=True,
                hide_index=True
            )

    else:
        st.info("No monthly analysis data is available.")

    # --------------------------------------------------
    # Previous Month vs Current Month
    # --------------------------------------------------

    st.subheader("📈 Previous Month vs Current Month")

    mom_themes_df = display_dataframe(
        analysis["mom"]["themes"]
    )

    mom_columns = [
        "llm_theme",
        "previous_month",
        "current_month",
        "count_change",
        "percentage_display",
        "mom_status"
    ]

    if not mom_themes_df.empty:

        mom_display_df = mom_themes_df[
            mom_columns
        ].copy()

        mom_display_df = mom_display_df.rename(
            columns={
                "llm_theme": "Theme",
                "previous_month": "Previous Month",
                "current_month": "Current Month",
                "count_change": "Change",
                "percentage_display": "% Change",
                "mom_status": "Status"
            }
        )

        st.dataframe(
            mom_display_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No month-over-month comparison is available.")

    # --------------------------------------------------
    # Safety Insights
    # --------------------------------------------------

    st.subheader("🔎 Safety Insights")

    insight_tab1, insight_tab2, insight_tab3 = st.tabs([
        "🚨 New Issues",
        "🔄 Recurring Issues",
        "✅ Disappeared Issues"
    ])

    # --------------------------------------------------
    # New Issues
    # --------------------------------------------------

    with insight_tab1:

        new_issues_df = display_dataframe(
            analysis["insights"]["new"]
        )

        new_columns = [
            "Product_Name",
            "Feature_Type",
            "llm_theme",
            "current_month",
            "count_change",
            "mom_status"
        ]

        if not new_issues_df.empty:

            new_issues_display = new_issues_df[
                new_columns
            ].copy()

            new_issues_display = new_issues_display.rename(
                columns={
                    "Product_Name": "Product",
                    "Feature_Type": "Feature",
                    "llm_theme": "Theme",
                    "current_month": "Current Count",
                    "count_change": "Change",
                    "mom_status": "Status"
                }
            )

            st.dataframe(
                new_issues_display,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No new issues found.")

    # --------------------------------------------------
    # Recurring Issues
    # --------------------------------------------------

    with insight_tab2:

        recurring_features_df = display_dataframe(
            analysis["insights"]["recurring"]["features"]
        )

        recurring_columns = [
            "Product_Name",
            "Feature_Type",
            "llm_theme",
            "months_observed",
            "observed_months",
            "total_occurrences"
        ]

        if not recurring_features_df.empty:

            recurring_features_display = (
                recurring_features_df[
                    recurring_columns
                ].copy()
            )

            recurring_features_display = (
                recurring_features_display.rename(
                    columns={
                        "Product_Name": "Product",
                        "Feature_Type": "Feature",
                        "llm_theme": "Theme",
                        "months_observed": "Months Observed",
                        "observed_months": "Observed Months",
                        "total_occurrences": "Total Occurrences"
                    }
                )
            )

            st.dataframe(
                recurring_features_display,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No recurring issues found.")

    # --------------------------------------------------
    # Disappeared Issues
    # --------------------------------------------------

    with insight_tab3:

        disappeared_issues_df = display_dataframe(
            analysis["insights"]["disappeared"]
        )

        disappeared_columns = [
            "Product_Name",
            "Feature_Type",
            "llm_theme",
            "previous_month",
            "count_change",
            "mom_status"
        ]

        if not disappeared_issues_df.empty:

            disappeared_issues_display = (
                disappeared_issues_df[
                    disappeared_columns
                ].copy()
            )

            disappeared_issues_display = (
                disappeared_issues_display.rename(
                    columns={
                        "Product_Name": "Product",
                        "Feature_Type": "Feature",
                        "llm_theme": "Theme",
                        "previous_month": "Previous Count",
                        "count_change": "Change",
                        "mom_status": "Status"
                    }
                )
            )

            st.dataframe(
                disappeared_issues_display,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No disappeared issues found.")

    # --------------------------------------------------
    # Success
    # --------------------------------------------------

    st.success("Analysis completed successfully!")


# --------------------------------------------------
# Q&A Chat
# --------------------------------------------------

st.subheader("💬 Ask About Your Safety Data")

if "analysis" in st.session_state:

    if "qa_messages" not in st.session_state:
        st.session_state["qa_messages"] = []

    # ----------------------------------------------
    # Display Chat History
    # ----------------------------------------------

    for message in st.session_state["qa_messages"]:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    # ----------------------------------------------
    # Chat Input
    # ----------------------------------------------

    user_question = st.chat_input(
        "Ask a question about the safety data..."
    )

    if user_question:

        st.session_state["qa_messages"].append(
            {
                "role": "user",
                "content": user_question
            }
        )

        with st.chat_message("user"):
            st.write(user_question)

        # ------------------------------------------
        # Call FastAPI Q&A Endpoint
        # ------------------------------------------

        try:

            with st.spinner("Analyzing your question..."):

                response = requests.post(
                    f"{API_BASE_URL}/qa",
                    json={
                        "question": user_question
                    },
                    timeout=REQUEST_TIMEOUT
                )

            if response.status_code == 200:

                answer = response.json()["answer"]

                with st.chat_message("assistant"):
                    st.write(answer)

                st.session_state["qa_messages"].append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            else:

                st.error(
                    f"Q&A failed: {get_error_message(response)}"
                )

        except requests.exceptions.Timeout:

            st.error("The Q&A request timed out.")

        except requests.exceptions.ConnectionError:

            st.error(
                "Could not connect to the FastAPI backend."
            )

        except requests.exceptions.RequestException as exc:

            st.error(f"Q&A request failed: {str(exc)}")

else:

    st.info(
        "Upload and analyze a CSV before asking questions."
    )

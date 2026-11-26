import pandas as pd
import streamlit as st
import requests


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Safety Insights Factory",
    page_icon="🛡️",
    layout="wide"
)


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


# --------------------------------------------------
# Analyze button
# --------------------------------------------------

if uploaded_file is not None:

    st.success(
        f"File selected: {uploaded_file.name}"
    )

    if st.button("Analyze"):

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                "text/csv"
            )
        }

        response = requests.post(
            "http://127.0.0.1:8000/analysis/upload",
            files=files
        )

        if response.status_code == 200:

            st.session_state["analysis"] = response.json()

        else:

            st.error(
                f"Analysis failed: {response.text}"
            )

    # --------------------------------------------------
    # Display analysis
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

        themes_df = pd.DataFrame(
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

        monthly_themes_df = pd.DataFrame(
            analysis["monthly"]["themes"]
        )

        monthly_products_df = pd.DataFrame(
            analysis["monthly"]["products"]
        )

        monthly_features_df = pd.DataFrame(
            analysis["monthly"]["features"]
        )

        # --------------------------------------------------
        # Month selector
        # --------------------------------------------------

        months = sorted(
            monthly_themes_df["Year_Month"].unique()
        )

        selected_month = st.selectbox(
            "Select Month",
            ["All Months"] + months
        )

        # --------------------------------------------------
        # Filter monthly data
        # --------------------------------------------------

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

        # --------------------------------------------------
        # Temporary debugging
        # --------------------------------------------------

        st.write(
            "Selected month:",
            selected_month
        )

        st.write(
            "Rows before filtering:",
            len(monthly_themes_df)
        )

        st.write(
            "Rows after filtering:",
            len(filtered_themes_df)
        )

        # --------------------------------------------------
        # Monthly tabs
        # --------------------------------------------------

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

        # --------------------------------------------------
        # Previous vs Current Month
        # --------------------------------------------------

        st.subheader(
            "📈 Previous Month vs Current Month"
        )

        mom_themes_df = pd.DataFrame(
            analysis["mom"]["themes"]
        )

        mom_display_df = mom_themes_df[
            [
                "llm_theme",
                "previous_month",
                "current_month",
                "count_change",
                "percentage_display",
                "mom_status"
            ]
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

            new_issues_df = pd.DataFrame(
                analysis["insights"]["new"]
            )

            new_issues_display = new_issues_df[
                [
                    "Product_Name",
                    "Feature_Type",
                    "llm_theme",
                    "current_month",
                    "count_change",
                    "mom_status"
                ]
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

        # --------------------------------------------------
        # Recurring Issues
        # --------------------------------------------------

        with insight_tab2:

            recurring_features_df = pd.DataFrame(
                analysis["insights"]["recurring"]["features"]
            )

            recurring_features_display = recurring_features_df[
                [
                    "Product_Name",
                    "Feature_Type",
                    "llm_theme",
                    "months_observed",
                    "observed_months",
                    "total_occurrences"
                ]
            ].copy()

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

        # --------------------------------------------------
        # Disappeared Issues
        # --------------------------------------------------

        with insight_tab3:

            disappeared_issues_df = pd.DataFrame(
                analysis["insights"]["disappeared"]
            )

            disappeared_issues_display = disappeared_issues_df[
                [
                    "Product_Name",
                    "Feature_Type",
                    "llm_theme",
                    "previous_month",
                    "count_change",
                    "mom_status"
                ]
            ].copy()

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

        # --------------------------------------------------
        # Success
        # --------------------------------------------------

        st.success(
            "Analysis completed successfully!"
        )

st.subheader("💬 Ask About Your Safety Data")

if "analysis" in st.session_state:

    # Store chat history
    if "qa_messages" not in st.session_state:
        st.session_state["qa_messages"] = []

    # Display previous messages
    for message in st.session_state["qa_messages"]:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Chat input
    user_question = st.chat_input(
        "Ask a question about the safety data..."
    )

    if user_question:

        # Display user question
        st.session_state["qa_messages"].append(
            {
                "role": "user",
                "content": user_question
            }
        )

        with st.chat_message("user"):
            st.write(user_question)

        # Call FastAPI
        response = requests.post(
            "http://127.0.0.1:8000/qa",
            json={
                "question": user_question
            }
        )

        if response.status_code == 200:

            answer = response.json()["answer"]

            # Display answer
            with st.chat_message("assistant"):
                st.write(answer)

            # Save answer to chat history
            st.session_state["qa_messages"].append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

        else:

            st.error(
                f"Q&A failed: {response.text}"
            )

else:

    st.info(
        "Upload and analyze a CSV before asking questions."
    )
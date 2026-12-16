
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================
st.set_page_config(
    page_title="EduPro | Student Intelligence",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_PATH = Path(__file__).resolve().parent
MODEL_PATH = BASE_PATH / "Models"

# ==================================================
# 2. PROFESSIONAL CUSTOM CSS
# ==================================================
st.markdown("""
<style>
    .stApp {
        background: #F4F7FC;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #071D3A, #123B68);
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    .main-title {
        font-size: 32px;
        font-weight: 800;
        color: #102B50;
        margin-bottom: 0;
    }

    .sub-title {
        color: #64748B;
        font-size: 15px;
        margin-top: 4px;
        margin-bottom: 25px;
    }

    .section-title {
        color: #102B50;
        font-size: 21px;
        font-weight: 750;
        margin-top: 12px;
        margin-bottom: 15px;
    }

    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #E2E8F0;
        padding: 19px;
        border-radius: 15px;
        box-shadow: 0 3px 12px rgba(15, 40, 75, 0.06);
    }

    div[data-testid="stMetricLabel"] {
        color: #64748B;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        color: #123B68;
        font-weight: 800;
    }

    div[data-testid="stPlotlyChart"] {
        background: white;
        border: 1px solid #E2E8F0;
        border-radius: 15px;
        padding: 10px;
    }

    .insight-card {
        background: white;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 18px;
        margin-bottom: 12px;
        color: #243B53;
    }

    .footer {
        text-align: center;
        color: #64748B;
        padding: 20px;
        font-size: 13px;
    }

    hr {
        border-color: #E2E8F0;
    }
</style>
""", unsafe_allow_html=True)

# ==================================================
# 3. LOAD DATA
# ==================================================
@st.cache_data
def load_data():
    students = pd.read_csv(MODEL_PATH / "learner_segments.csv")
    recommendations = pd.read_csv(
        MODEL_PATH / "personalized_recommendations.csv"
    )
    courses = pd.read_csv(MODEL_PATH / "course_catalog.csv")
    evaluation = pd.read_csv(
        MODEL_PATH / "recommendation_evaluation_summary.csv"
    )

    return students, recommendations, courses, evaluation


try:
    students, recommendations, courses, evaluation = load_data()
except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()

# ==================================================
# 4. SIDEBAR
# ==================================================
with st.sidebar:
    st.markdown("# 🎓 EduPro")
    st.caption("STUDENT INTELLIGENCE PLATFORM")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard Overview",
            "Learner Profile Explorer",
            "Personalized Recommendations",
            "Segment Comparison"
        ]
    )

    st.divider()
# ==================================================
# 5. HEADER
# ==================================================
st.markdown(
    '<div class="main-title">EduPro | Student Intelligence Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Student Segmentation & Personalized Course Recommendation System'
    '</div>',
    unsafe_allow_html=True
)

# ==================================================
# 6. DASHBOARD OVERVIEW
# ==================================================
if page == "Dashboard Overview":

    st.markdown(
        '<div class="section-title">📊 Platform Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("👥 Total Learners", f"{students['UserID'].nunique():,}")
    col2.metric("🎯 Learner Segments", students["Segment"].nunique())
    col3.metric("📚 Available Courses", courses["CourseID"].nunique())
    col4.metric("⭐ Recommendations", f"{len(recommendations):,}")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.markdown("### Learner Segment Distribution")

        segment_data = (
            students["Segment"]
            .value_counts()
            .rename_axis("Segment")
            .reset_index(name="Learners")
        )

        fig_segment = px.pie(
            segment_data,
            names="Segment",
            values="Learners",
            hole=0.58,
            color_discrete_sequence=px.colors.qualitative.Bold
        )

        fig_segment.update_layout(
            height=390,
            margin=dict(t=20, b=20, l=10, r=10),
            legend_title="Learner Segment"
        )

        st.plotly_chart(fig_segment, use_container_width=True)

    with right:
        st.markdown("### Course Category Distribution")

        category_data = (
            courses["CourseCategory"]
            .value_counts()
            .rename_axis("Category")
            .reset_index(name="Courses")
        )

        fig_category = px.bar(
            category_data,
            x="Category",
            y="Courses",
            color="Courses",
            color_continuous_scale="Blues",
            text="Courses"
        )

        fig_category.update_layout(
            height=390,
            xaxis_title="Course Category",
            yaxis_title="Number of Courses",
            showlegend=False,
            margin=dict(t=20, b=20, l=10, r=10)
        )

        st.plotly_chart(fig_category, use_container_width=True)

    st.divider()

    left, right = st.columns(2)

    with left:
        st.markdown("### 📌 Recommendation Evaluation")

        metrics = evaluation.set_index("Metric")["Value"]

        a, b = st.columns(2)
        a.metric(
            "Hybrid Precision@5",
            f"{metrics.get('Hybrid Precision@5 (%)', 0):.2f}%"
        )
        b.metric(
            "Mean Recall@5",
            f"{metrics.get('Mean Recall@5 (%)', 0):.2f}%"
        )

        a, b = st.columns(2)
        a.metric(
            "Catalog Coverage",
            f"{metrics.get('Catalog Coverage (%)', 0):.2f}%"
        )
        b.metric(
            "Evaluated Learners",
            f"{int(metrics.get('Evaluated Learners', 0)):,}"
        )

    with right:
        st.markdown("### 🏆 Most Recommended Courses")

        top_courses = (
            recommendations["CourseName"]
            .value_counts()
            .head(5)
            .rename_axis("Course")
            .reset_index(name="Recommendation Count")
        )

        fig_top = px.bar(
            top_courses.sort_values("Recommendation Count"),
            x="Recommendation Count",
            y="Course",
            orientation="h",
            text="Recommendation Count",
            color="Recommendation Count",
            color_continuous_scale="Teal"
        )

        fig_top.update_layout(
            height=330,
            showlegend=False,
            margin=dict(t=10, b=10, l=10, r=10)
        )

        st.plotly_chart(fig_top, use_container_width=True)

    st.info(
        "Evaluation note: Hybrid Precision@5 is 5.25%. "
        "The model matched the cluster popularity baseline "
        "in the temporal evaluation."
    )

# ==================================================
# 7. LEARNER PROFILE EXPLORER
# ==================================================
elif page == "Learner Profile Explorer":

    st.markdown("## 👤 Learner Profile Explorer")

    user_id = st.selectbox(
        "Select Learner ID",
        sorted(students["UserID"].unique())
    )

    student = students[students["UserID"] == user_id].iloc[0]

    st.success(f"Learner Segment: {student['Segment']}")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Age", int(student["Age"]))
    c2.metric("Gender", student["Gender"])
    c3.metric("Total Enrollments", int(student["Total_Transactions"]))
    c4.metric("Total Spending", f"₹{student['Total_Spending']:,.2f}")

    st.divider()

    st.markdown("### Learning Preferences")

    c1, c2, c3 = st.columns(3)

    c1.metric("Preferred Category", student["Preferred_Category"])
    c2.metric("Preferred Level", student["Preferred_Level"])
    c3.metric(
        "Average Course Rating",
        f"{student['Average_Course_Rating']:.2f}/5"
    )

    st.markdown("### Learning Level Distribution")

    level_data = pd.DataFrame({
        "Level": ["Beginner", "Intermediate", "Advanced"],
        "Enrollments": [
            student["Beginner_Count"],
            student["Intermediate_Count"],
            student["Advanced_Count"]
        ]
    })

    fig_level = px.bar(
        level_data,
        x="Level",
        y="Enrollments",
        color="Level",
        text="Enrollments",
        color_discrete_sequence=["#3987F5", "#8B5CF6", "#10B981"]
    )

    fig_level.update_layout(
        height=350,
        showlegend=False
    )

    st.plotly_chart(fig_level, use_container_width=True)

    st.markdown("### Enrollment Period")

    st.write(
        f"**First Enrollment:** {student['First_Enrollment']}"
    )
    st.write(
        f"**Last Enrollment:** {student['Last_Enrollment']}"
    )

# ==================================================
# 8. PERSONALIZED RECOMMENDATIONS
# ==================================================
elif page == "Personalized Recommendations":

    st.markdown("## ✨ Personalized Course Recommendations")

    user_id = st.selectbox(
        "Select Learner",
        sorted(students["UserID"].unique())
    )

    student = students[students["UserID"] == user_id].iloc[0]

    st.success(f"Segment: {student['Segment']}")

    st.write(
        f"Preferred Category: **{student['Preferred_Category']}**"
        f" | Preferred Level: **{student['Preferred_Level']}**"
    )

    c1, c2 = st.columns(2)

    with c1:
        category_filter = st.selectbox(
            "Course Category",
            ["All"] + sorted(courses["CourseCategory"].unique())
        )

    with c2:
        level_filter = st.selectbox(
            "Course Level",
            ["All"] + sorted(courses["CourseLevel"].unique())
        )

    result = recommendations[
        recommendations["UserID"] == user_id
    ].copy()

    if category_filter != "All":
        result = result[
            result["CourseCategory"] == category_filter
        ]

    if level_filter != "All":
        result = result[
            result["CourseLevel"] == level_filter
        ]

    result = result.sort_values(
        "Recommendation_Score",
        ascending=False
    )

    st.markdown("### Recommended Courses")

    if result.empty:
        st.warning("No courses match the selected filters.")
    else:
        st.dataframe(
            result[
                [
                    "CourseID",
                    "CourseName",
                    "CourseCategory",
                    "CourseType",
                    "CourseLevel",
                    "CoursePrice",
                    "CourseRating",
                    "Recommendation_Score"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

# ==================================================
# 9. SEGMENT COMPARISON
# ==================================================
elif page == "Segment Comparison":

    st.markdown("## 📈 Segment Comparison & Analytics")

    summary = students.groupby("Segment").agg(
        Learners=("UserID", "nunique"),
        Avg_Enrollments=("Total_Transactions", "mean"),
        Avg_Spending=("Total_Spending", "mean"),
        Avg_Rating=("Average_Course_Rating", "mean"),
        Avg_Category_Diversity=("Category_Diversity", "mean"),
        Advanced_Ratio=("Advanced_Ratio", "mean"),
        Paid_Ratio=("Paid_Enrollment_Ratio", "mean")
    ).round(2)

    st.markdown("### Segment Performance Summary")

    st.dataframe(
        summary,
        use_container_width=True
    )

    st.divider()

    metric = st.selectbox(
        "Choose Comparison Metric",
        [
            "Learners",
            "Avg_Enrollments",
            "Avg_Spending",
            "Avg_Rating",
            "Avg_Category_Diversity",
            "Advanced_Ratio",
            "Paid_Ratio"
        ]
    )

    fig_comparison = px.bar(
        summary.reset_index(),
        x="Segment",
        y=metric,
        color=metric,
        text=metric,
        color_continuous_scale="Blues"
    )

    fig_comparison.update_layout(
        height=450,
        xaxis_title="Learner Segment",
        yaxis_title=metric,
        showlegend=False
    )

    st.plotly_chart(
        fig_comparison,
        use_container_width=True
    )

    st.divider()

    selected_segment = st.selectbox(
        "Explore Learners in a Segment",
        sorted(students["Segment"].unique())
    )

    segment_data = students[
        students["Segment"] == selected_segment
    ]

    st.write(f"Total Learners: **{len(segment_data)}**")

    st.dataframe(
        segment_data[
            [
                "UserID",
                "Age",
                "Gender",
                "Total_Transactions",
                "Total_Spending",
                "Preferred_Category",
                "Preferred_Level"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

# ==================================================
# 10. FOOTER
# ==================================================
st.divider()

st.markdown(
    '<div class="footer">'
    '🎓 EduPro | Student Segmentation & Personalized Course '
    'Recommendation System'
    '</div>',
    unsafe_allow_html=True
)

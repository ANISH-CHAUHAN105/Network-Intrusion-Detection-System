
import streamlit as st
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
LOGO_PATH = BASE_DIR / "assets" / "gbpuat_logo.jpg"



def render_header():

    with st.container(border=True):

        logo_col, title_col = st.columns(
            [1, 6],
            vertical_alignment="center"
        )

        with logo_col:
            if LOGO_PATH.exists():
                st.image(str(LOGO_PATH), width=125)
            else:
                st.warning("University logo not found.")

        with title_col:
            st.caption("G.B. PANT UNIVERSITY OF AGRICULTURE AND TECHNOLOGY")

            st.subheader("College of Technology")

            st.title("Network Intrusion Detection System")

            st.caption(
                "Machine Learning Based Network Intrusion Detection"
            )

    st.markdown("---")


def render_footer():

    st.markdown("### Project Information")

    with st.container(border=True):

        left_col, right_col = st.columns(
            [1.2, 1],
            vertical_alignment="top"
        )

        with left_col:
            st.markdown("#### 🛡️ About the Project")

            st.markdown(
                "**Network Intrusion Detection System**"
            )

            st.caption(
                "Machine Learning Based Network Intrusion Detection"
            )

            st.markdown("---")

            st.markdown("**Department**")
            st.write("Computer Engineering")

            st.markdown("**Institution**")
            st.write("College of Technology, GBPUAT Pantnagar")

        with right_col:
            st.markdown("#### 👨‍💻 Project Team")

            team_members = [
                "Anish Chauhan",
                "Akshay Joshi",
                "Aditya Samant",
                "Rakshit Pant"
            ]

            for member in team_members:
                st.markdown(f"• {member}")

            st.markdown("---")

            st.markdown("**Project Guide**")
            st.write("Dr. S.D. Samantaray (HOD)")

    # Academic year
    st.markdown("")

    left, center, right = st.columns([1, 2, 1])

    with center:
        st.caption(
            "Academic Year 2026–27 | Computer Engineering"
        )

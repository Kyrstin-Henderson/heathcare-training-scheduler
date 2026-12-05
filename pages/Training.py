
import sqlite3
from pathlib import Path
from contextlib import closing

import pandas as pd
import streamlit as st

# Database location
DB_PATH = Path(__file__).resolve().parent.parent / "database" / "database.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with closing(get_connection()) as conn:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS trainings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    training_name TEXT NOT NULL,
                    duration_hours INTEGER NOT NULL,
                    category TEXT NOT NULL,
                    renewal_period_days INTEGER NOT NULL,
                    priority TEXT NOT NULL
                )
            """)


def import_trainings_from_csv():
    csv_path = Path(__file__).resolve().parent.parent / "data" / "training_data.csv"

    trainings = pd.read_csv(csv_path)

    for _, row in trainings.iterrows():
        add_training(
            str(row["training_name"]),
            int(row["duration_hours"]),
            row["category"],
            int(row["renewal_period_days"]),
            row["priority"]
        )


def add_training(
    training_name,
    duration_hours,
    category,
    renewal_period_days,
    priority
):
    # Remove unnecessary spaces from training name
    training_name = " ".join(training_name.split())

    if not training_name:
        raise ValueError("Please enter a training name.")

    with closing(get_connection()) as conn:
        with conn:

            # Prevent simultaneous duplicate inserts
            conn.execute("BEGIN IMMEDIATE")

            # Check for an existing training name
            existing_trainings = conn.execute(
                "SELECT training_name FROM trainings"
            ).fetchall()

            for row in existing_trainings:

                existing_name = " ".join(row[0].split())

                if existing_name.casefold() == training_name.casefold():
                    return False

            # Save training if it does not exist
            conn.execute(
                """
                INSERT INTO trainings (
                    training_name,
                    duration_hours,
                    category,
                    renewal_period_days,
                    priority
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    training_name,
                    duration_hours,
                    category,
                    renewal_period_days,
                    priority
                )
            )

    return True


def get_trainings():
    with closing(get_connection()) as conn:
        return pd.read_sql_query(
            """
            SELECT
                training_name AS Training,
                category AS Category,
                priority AS Priority,
                duration_hours AS Hours,
                renewal_period_days AS Renewal_Days
            FROM trainings
            ORDER BY id
            """,
            conn
        )


# Create table if needed
initialize_database()

with closing(get_connection()) as conn:
    count = pd.read_sql_query(
        "SELECT COUNT(*) AS count FROM trainings",
        conn
    )

if count.iloc[0]["count"] == 0:
    import_trainings_from_csv()


st.title("Training Management")
st.write("Manage training courses and requirements.")

# ------------------------
# Add Training Form
# ------------------------

st.subheader("Add New Training")

with st.form("training_form"):

    training_name = st.text_input("Training Name")

    duration_hours = st.number_input(
        "Duration (Hours)",
        min_value=1,
        max_value=40,
        value=2
    )

    category = st.selectbox(
        "Category",
        [
            "Compliance",
            "Clinical",
            "Safety",
            "Technology",
            "Documentation",
            "Patient Safety"
        ]
    )

    renewal_period_days = st.number_input(
        "Renewal Period (Days)",
        min_value=30,
        max_value=3650,
        value=365
    )

    priority = st.selectbox(
        "Priority",
        ["High", "Medium", "Low"]
    )

    submitted = st.form_submit_button("Add Training")

    if submitted:

        if not training_name.strip():

            st.error("Please enter a training name.")

        else:

            try:

                added = add_training(
                    training_name,
                    duration_hours,
                    category,
                    renewal_period_days,
                    priority
                )

                if added:

                    st.success("Training added successfully!")

                else:

                    st.error(
                        "A training course with this name already exists."
                    )

            except sqlite3.Error:

                st.error(
                    "Could not save training."
                )

# ------------------------
# Display Trainings
# ------------------------

st.subheader("Training Catalog")

try:

    trainings = get_trainings()

    if not trainings.empty:

        # Metrics
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Trainings",
                len(trainings)
            )

        with col2:
            st.metric(
                "Categories",
                trainings["Category"].nunique()
            )

        with col3:
            st.metric(
                "High Priority",
                len(
                    trainings[
                        trainings["Priority"] == "High"
                    ]
                )
            )

        st.divider()

        # Search
        search = st.text_input(
            "Search Trainings"
        )

        category_filter = st.selectbox(
            "Category Filter",
            ["All"]
            + sorted(
                trainings["Category"]
                .unique()
                .tolist()
            )
        )

        filtered = trainings.copy()

        if search:

            filtered = filtered[
                filtered["Training"]
                .str.contains(
                    search,
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        if category_filter != "All":

            filtered = filtered[
                filtered["Category"]
                == category_filter
            ]

        filtered.index = range(
            1,
            len(filtered) + 1
        )

        filtered.index.name = "#"

        st.dataframe(
            filtered,
            use_container_width=True
        )

    else:

        st.info(
            "No trainings have been added yet."
        )

except sqlite3.Error:

    st.error(
        "Could not load training records."
    )

from sqlalchemy import inspect, text

from app.database import engine


inspector = inspect(engine)


# Add user_id to medicines table

medicine_columns = [
    column["name"]
    for column in inspector.get_columns("medicines")
]

if "user_id" not in medicine_columns:
    with engine.begin() as connection:
        connection.execute(
            text(
                "ALTER TABLE medicines "
                "ADD COLUMN user_id INTEGER REFERENCES users(id)"
            )
        )

    print("Medicine user_id column added.")
else:
    print("Medicine user_id column already exists.")


# Add user_id to reminder_history table

history_columns = [
    column["name"]
    for column in inspector.get_columns("reminder_history")
]

if "user_id" not in history_columns:
    with engine.begin() as connection:
        connection.execute(
            text(
                "ALTER TABLE reminder_history "
                "ADD COLUMN user_id INTEGER REFERENCES users(id)"
            )
        )

    print("Reminder history user_id column added.")
else:
    print("Reminder history user_id column already exists.")


# Assign existing medicines to User ID 1

with engine.begin() as connection:
    result = connection.execute(
        text(
            "UPDATE medicines SET user_id = 1 "
            "WHERE user_id IS NULL"
        )
    )

    print("Medicines assigned to User ID 1:", result.rowcount)


# Assign existing history records to their medicine owners

with engine.begin() as connection:
    result = connection.execute(
        text("""
            UPDATE reminder_history
            SET user_id = (
                SELECT medicines.user_id
                FROM medicines
                WHERE medicines.id = reminder_history.medicine_id
            )
            WHERE user_id IS NULL
        """)
    )

    print("History records assigned to owners:", result.rowcount)

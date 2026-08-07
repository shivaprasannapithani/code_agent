import streamlit as st
import os
import pandas as pd
import gspread
from dotenv import load_dotenv
from pathlib import Path
from oauth2client.service_account import ServiceAccountCredentials
from dateutil.parser import parse
from datetime import datetime
from openai import OpenAI

# =====================================================
# LOAD API KEY
# =====================================================

env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    st.error("OPENAI_API_KEY not found in .env file")
    st.stop()

client = OpenAI(api_key=OPENAI_API_KEY)

# =====================================================
# GOOGLE SHEETS
# =====================================================

@st.cache_resource
def connect():
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive",
    ]
    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "credentials.json", scope
    )
    return gspread.authorize(creds)

@st.cache_data
def load_data():
    gc = connect()

    pilots_sheet = gc.open("Skylark_Drones").worksheet("pilot_roaster")
    drones_sheet = gc.open("Skylark_Drones").worksheet("drone_fleet")
    missions_sheet = gc.open("Skylark_Drones").worksheet("missions")

    pilots = pd.DataFrame(pilots_sheet.get_all_records())
    drones = pd.DataFrame(drones_sheet.get_all_records())
    missions = pd.DataFrame(missions_sheet.get_all_records())

    return pilots, drones, missions, pilots_sheet, missions_sheet

def sync_sheet(sheet, df):
    sheet.clear()
    sheet.update([df.columns.values.tolist()] + df.values.tolist())

pilots, drones, missions, pilot_sheet, mission_sheet = load_data()

# =====================================================
# BUSINESS LOGIC
# =====================================================

def calculate_cost(rate, start, end):
    days = (end - start).days + 1
    return rate * days

def dates_overlap(start1, end1, start2, end2):
    return max(start1, start2) <= min(end1, end2)

def find_best_pilot(mission):

    start = parse(mission["start_date"])
    end = parse(mission["end_date"])

    candidates = []

    for _, pilot in pilots.iterrows():

        if pilot["status"] != "Available":
            continue

        if mission["required_skills"] not in pilot["skills"]:
            continue

        if mission["required_certs"] not in pilot["certifications"]:
            continue

        if pilot["location"] != mission["location"]:
            continue

        cost = calculate_cost(float(pilot["daily_rate_inr"]), start, end)

        if cost > float(mission["mission_budget_inr"]):
            continue

        candidates.append((pilot, cost))

    if not candidates:
        return None, None

    return sorted(candidates, key=lambda x: x[1])[0]

def find_best_drone(mission):

    for _, drone in drones.iterrows():

        if drone["status"] != "Available":
            continue

        if drone["location"] != mission["location"]:
            continue

        if drone["maintenance_due"] == "Yes":
            continue

        if mission["weather_forecast"] == "Rainy" and drone["weather_resistance"] != "IP43":
            continue

        return drone

    return None

# =====================================================
# AI EXPLANATION
# =====================================================

def ai_explain(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a Drone Operations AI."},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content

# =====================================================
# CONVERSATIONAL AGENT
# =====================================================

def handle_query(user_input):

    user_lower = user_input.lower()

    # -------------------------------------------
    # 1. SHOW AVAILABLE PILOTS
    # -------------------------------------------

    if "available pilot" in user_lower:

        df = pilots[pilots["status"] == "Available"]

        if "bangalore" in user_lower:
            df = df[df["location"].str.contains("bangalore", case=False)]

        if "thermal" in user_lower:
            df = df[df["certifications"].str.contains("thermal", case=False)]

        if df.empty:
            return "No matching pilots found."

        return df.to_string(index=False)

    # -------------------------------------------
    # 2. SHOW DRONES
    # -------------------------------------------

    if "drone" in user_lower:

        df = drones[drones["status"] == "Available"]

        if "rain" in user_lower:
            df = df[df["weather_resistance"] == "IP43"]

        if df.empty:
            return "No matching drones found."

        return df.to_string(index=False)

    # -------------------------------------------
    # 3. ASSIGN MISSION
    # -------------------------------------------

    if "assign" in user_lower:

        mission_id = None
        for word in user_input.split():
            if word.upper().startswith("PRJ"):
                mission_id = word.upper()

        if not mission_id:
            return "Please specify mission ID (e.g., PRJ002)"

        mission_df = missions[missions["project_id"] == mission_id]

        if mission_df.empty:
            return "Mission not found."

        mission = mission_df.iloc[0]

        pilot, cost = find_best_pilot(mission)
        drone = find_best_drone(mission)

        if pilot is None:
            return "No suitable pilot found."
        if drone is None:
            return "No suitable drone found."

        explanation = ai_explain(
            f"""
            Mission: {mission}
            Selected Pilot: {pilot}
            Cost: {cost}
            Drone: {drone}
            Explain why this is safe and optimal.
            """
        )

        return explanation

    # -------------------------------------------
    # 4. URGENT REASSIGNMENT
    # -------------------------------------------

    if "urgent" in user_lower:

        mission_id = None
        for word in user_input.split():
            if word.upper().startswith("PRJ"):
                mission_id = word.upper()

        if not mission_id:
            return "Please specify mission ID."

        mission_df = missions[missions["project_id"] == mission_id]

        if mission_df.empty:
            return "Mission not found."

        mission = mission_df.iloc[0]
        old_pilot = mission["assigned_pilot"]

        pilots.loc[pilots["name"] == old_pilot, "status"] = "On Leave"
        sync_sheet(pilot_sheet, pilots)

        return f"{old_pilot} marked On Leave. Reassignment initiated."

    return "I can help with pilots, drones, and mission assignment."

# =====================================================
# STREAMLIT CHAT UI
# =====================================================

st.title("🚁 Skylark Drone Operations AI Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Ask about pilots, drones, missions...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    response = handle_query(user_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    with st.chat_message("assistant"):
        st.markdown(response)
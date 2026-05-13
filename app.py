import os

import streamlit as st

from openai import OpenAI

from dotenv import load_dotenv

from src.ai import generate_content

from src.prompts import (

    build_event_context,

    build_newsletter_prompt,

    build_instagram_prompt,

    build_story_prompt,

    build_full_newsletter_prompt,

)
from src.storage import (

    add_event,

    load_events,

)

# -----------------------------

# CONFIG

# -----------------------------

st.set_page_config(

    page_title="ClubOps AI",

    page_icon="🟠",

    layout="wide"

)

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# -----------------------------

# STYLING

# -----------------------------

st.markdown("""

<style>

    .stApp {

        background-color: #f7f9fc;

    }

    .main .block-container {

        max-width: 1000px;

        padding-top: 2rem;

        padding-bottom: 3rem;

    }

    .hero {

        background: white;

        padding: 2rem 2.5rem;

        border-radius: 18px;

        border-top: 6px solid #FF5F05;

        margin-bottom: 2rem;

        box-shadow: 0 2px 12px rgba(0,0,0,0.06);

    }

    .hero-title {

        color: #13294B;

        font-size: 2.7rem;

        font-weight: 800;

        margin-bottom: 0.3rem;

    }

    .hero-subtitle {

        color: #4a5568;

        font-size: 1.05rem;

    }

    h2, h3 {

        color: #13294B;

    }

    div[data-testid="stButton"] button {

        background-color: #13294B;

        color: white;

        border-radius: 10px;

        border: none;

        padding: 0.75rem 1.5rem;

        font-weight: 600;

        width: 100%;

    }

    div[data-testid="stButton"] button:hover {

        background-color: #1d3e73;

        color: white;

    }

    .output-card {

        background: white;

        padding: 1.5rem;

        border-radius: 14px;

        margin-bottom: 1rem;

        border-left: 5px solid #FF5F05;

        box-shadow: 0 2px 10px rgba(0,0,0,0.05);

    }

</style>

""", unsafe_allow_html=True)


# -----------------------------

# INPUTS

# -----------------------------

col1, col2 = st.columns(2)

with col1:

    school = st.text_input("School Name", "University of Illinois")

    region = st.text_input("Region / Chapter", "Bay Area Illini")

    event_title = st.text_input("Event Title")

    event_type = st.selectbox(

        "Event Type",

        [

            "Game Watch",

            "Happy Hour",

            "Professional Networking",

            "Volunteer Event",

            "Hiking Event",

            "Speaker Event",

            "Other",

        ],

    )

    tone = st.selectbox(

        "Tone",

        [

            "Energetic",

            "Professional",

            "Casual",

            "Funny",

            "Young Alumni",

        ],

    )

with col2:

    date = st.text_input("Date")

    time = st.text_input("Time")

    venue = st.text_input("Venue")

    address = st.text_input("Address")

    rsvp_link = st.text_input("RSVP / Payment Link")

details = st.text_area(

    "Key Event Details",

    height=140

)

# -----------------------------

# SAVE EVENT

# -----------------------------

st.divider()

st.subheader("Save Event")

if st.button("Save Event"):

    event = {

        "school": school,

        "region": region,

        "event_title": event_title,

        "event_type": event_type,

        "date": date,

        "time": time,

        "venue": venue,

        "address": address,

        "rsvp_link": rsvp_link,

        "details": details,

    }

    add_event(event)

    st.success("Event saved successfully!")

# -----------------------------

# VIEW SAVED EVENTS

# -----------------------------

st.divider()

st.subheader("Saved Events")

events = load_events()

if len(events) == 0:

    st.info("No saved events yet.")

for event in events:

    with st.container(border=True):

        st.markdown(f"### {event['event_title']}")

        st.write(f"📅 {event['date']} — {event['time']}")

        st.write(f"📍 {event['venue']}")

        st.write(event['details'])

# -----------------------------

# GENERATE NEWSLETTER

# -----------------------------

st.divider()

if st.button("Generate Newsletter"):

    newsletter_prompt = build_full_newsletter_prompt(

        events,

        school,

        region,

        tone,

    )

    newsletter_output = generate_content(

        client,

        newsletter_prompt

    )

    st.subheader("Generated Newsletter")

    with st.container(border=True):

        st.markdown(newsletter_output)
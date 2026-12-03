import streamlit as st
from google import genai
import time
from datetime import date
from dotenv import load_dotenv
load_dotenv()

client = genai.Client()

import streamlit as st

st.set_page_config(
    page_title="" \
    "Travel Plaaner by SSC",
    page_icon="🚀",  # Optional: emoji or path to a favicon image
)


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');

    @keyframes floatPlane {
        0%, 100% { transform: translateY(0px) rotate(-2deg); }
        50% { transform: translateY(-9px) rotate(4deg); }
    }

    @keyframes softPulse {
        0%, 100% {
            opacity: 0.85;
            box-shadow: 0 0 0 rgba(168, 255, 120, 0);
        }
        50% {
            opacity: 1;
            box-shadow: 0 0 18px rgba(168, 255, 120, 0.22);
        }
    }

    .travel-hero {
        position: relative;
        overflow: hidden;
        font-family: 'Inter', sans-serif;
        background:
            radial-gradient(circle at 18% 20%, rgba(120, 255, 214, 0.14), transparent 45%),
            radial-gradient(circle at 85% 80%, rgba(168, 255, 120, 0.12), transparent 45%),
            linear-gradient(135deg, #0b171e 0%, #162c36 52%, #234656 100%);
        padding: 2.75rem 2rem;
        border-radius: 22px;
        color: #ffffff;
        text-align: center;
        box-shadow:
            0 18px 40px rgba(0, 0, 0, 0.42),
            inset 0 1px 0 rgba(255, 255, 255, 0.14);
        margin-bottom: 2rem;
        border: 1px solid rgba(168, 255, 120, 0.18);
        transition: transform 0.3s ease, border-color 0.3s ease;
    }

    .travel-hero:hover {
        transform: translateY(-2px);
        border-color: rgba(168, 255, 120, 0.35);
    }

    .travel-icon {
        display: inline-block;
        animation: floatPlane 3.8s ease-in-out infinite;
        font-size: 3.4rem;
        line-height: 1.1;
        margin-bottom: 10px;
        filter: drop-shadow(0 8px 16px rgba(0, 0, 0, 0.35));
    }

    .travel-title {
        font-size: clamp(2.1rem, 5vw, 3.1rem);
        margin: 0;
        font-weight: 800;
        letter-spacing: -0.6px;
        line-height: 1.15;
        background: linear-gradient(90deg, #ffffff 10%, #d9ffbe 55%, #78ffd6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .travel-subtitle {
        font-size: 1.12rem;
        margin: 12px auto 0;
        max-width: 580px;
        color: #d6e2ea;
        font-weight: 300;
        line-height: 1.55;
    }

    .travel-badge {
        margin-top: 20px;
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: rgba(255, 255, 255, 0.08);
        color: #eaffdc;
        padding: 7px 18px;
        border-radius: 999px;
        font-size: 0.88rem;
        font-weight: 500;
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(168, 255, 120, 0.28);
        animation: softPulse 3.2s ease-in-out infinite;
    }
    </style>

    <div class="travel-hero">
        <div class="travel-icon">🌍</div>
        <div class="travel-title">AI Travel Planner</div>
        <p class="travel-subtitle">
            Your intelligent companion for seamless journeys, tailored itineraries, and local secrets.
        </p>
        <div class="travel-badge">
            <span>🚀 Ready for takeoff</span>
            <span style="opacity: 0.5;">•</span>
            <span>Let's explore the world</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption("Your personal Trip Panner Assistant")

name = st.text_input("Enter Your name :: ")

destination = st.text_input("where do you want to travel ?")

location = st.text_input('Your Current Loaction ')

date = st.date_input("Date of travel", format="DD.MM.YYYY")

day = st.number_input("Trip Duration (Days) ", min_value= 1, max_value=30)

go_with = st.radio("Select the trip plan for ",["Family", "Friends", "Solo"])

if go_with == "Solo":
    member = 1
else:
    member = st.slider("Number of Travelers", 2, 10, 2)

buguet = st.number_input("Total Buguet for Trip In Rs.", min_value = 100)

language = st.selectbox("Select Language :", ["English", "Marathi", "Hindi", "Hinglish"], index=None ,placeholder="Choose languge for responce")

prompt = (f"""You are the Assistant and make Trip palan for {name}, so plan Trip {destination} from {location} for {day} with {go_with}
and no. person on trip {member} their Total buguet having {buguet}rs, in profetional manar you planed the trip and 
near the {destination} place also suggest  they cover in  {day} with time line ok answer give in {language} 
give answer in perfect manner and object orinted information give ok""")


if st.button("Plan Trip", type="primary"):
    if not name.strip():
        st.error("⚠️ Please enter the 'Name' ✘")
    elif not destination.strip():
        st.error("⚠️ Please enter the 'Where do you want to travel' ✘")
    elif not location.strip():
        st.error("⚠️ Please enter the 'Your Current Location' ✘")
    elif language is None:
        st.error("⚠️ Please enter the 'Choose languge for responce' ✘") 
        st.stop  

    else:
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=prompt,
            system_instruction="You are the profetional trip planer so yor response is manner full"
            )
        with st.spinner("Wait for it...", show_time=True):
            time.sleep(5)

        st.success("So You Trip plane is Ready...")
        st.write(interaction.output_text)




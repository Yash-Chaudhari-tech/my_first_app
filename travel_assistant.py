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
    "Travel Planner by SSC",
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

st.markdown(
    """
    <style>
    .stApp,
    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(circle at 12% 18%, rgba(56, 189, 248, 0.24), transparent 38%),
            radial-gradient(circle at 88% 14%, rgba(52, 211, 153, 0.16), transparent 40%),
            radial-gradient(circle at 50% 92%, rgba(14, 165, 233, 0.20), transparent 48%),
            linear-gradient(135deg, #040d14 0%, #0b2232 45%, #12394f 100%) !important;
        background-size: 220% 220% !important;
        animation: travelSky 22s ease-in-out infinite alternate !important;
    }

    @keyframes travelSky {
        0%   { background-position: 0% 0%; }
        50%  { background-position: 100% 45%; }
        100% { background-position: 15% 100%; }
    }

    [data-testid="stHeader"] {
        background: transparent !important;
    }

    .travel-bg-layer {
        position: fixed;
        inset: 0;
        overflow: hidden;
        pointer-events: none;
        z-index: 0;
    }

    /* Soft dashed horizon route line without SVG */
    .horizon-route {
        position: absolute;
        left: -10%;
        right: -10%;
        top: 54%;
        height: 180px;
        border-top: 2px dashed rgba(125, 211, 252, 0.18);
        border-radius: 50%;
        transform: rotate(-4deg);
    }

    .css-cloud {
        position: absolute;
        background: rgba(224, 242, 254, 0.10);
        border-radius: 999px;
        filter: blur(1px);
        box-shadow:
            24px -12px 0 8px rgba(224, 242, 254, 0.08),
            -26px -6px 0 4px rgba(224, 242, 254, 0.07);
        animation: cloudDrift linear infinite;
    }

    @keyframes cloudDrift {
        0%   { transform: translateX(-25vw); }
        100% { transform: translateX(120vw); }
    }

    .c1 { top: 10%; width: 140px; height: 36px; animation-duration: 52s; }
    .c2 { top: 28%; width: 190px; height: 46px; opacity: 0.8; animation-duration: 70s; animation-delay: -20s; }
    .c3 { top: 66%; width: 160px; height: 40px; opacity: 0.65; animation-duration: 60s; animation-delay: -12s; }
    .c4 { top: 82%; width: 130px; height: 32px; opacity: 0.55; animation-duration: 48s; animation-delay: -6s; }

    @keyframes flyWithTrail {
        0%   { transform: translate(-18vw, 24vh) rotate(-14deg); opacity: 0; }
        8%   { opacity: 0.42; }
        92%  { opacity: 0.42; }
        100% { transform: translate(118vw, -22vh) rotate(-10deg); opacity: 0; }
    }

    .plane-wrap {
        position: absolute;
        left: 0;
        display: inline-flex;
        align-items: center;
        gap: 6px;
        animation: flyWithTrail 20s linear infinite;
    }

    .plane-wrap.p1 { top: 24%; }
    .plane-wrap.p2 { top: 66%; animation: flyWithTrail 30s linear infinite -13s; opacity: 0.30; }

    .contrail {
        width: 120px;
        height: 2px;
        border-radius: 999px;
        background: linear-gradient(90deg, rgba(186, 230, 253, 0), rgba(186, 230, 253, 0.65));
    }

    .plane-icon {
        font-size: 1.65rem;
        filter: drop-shadow(0 0 12px rgba(56, 189, 248, 0.45));
    }

    @keyframes twinkle {
        0%, 100% { opacity: 0.12; transform: scale(0.8); }
        50%      { opacity: 0.65; transform: scale(1.25); }
    }

    .star {
        position: absolute;
        width: 3px;
        height: 3px;
        border-radius: 50%;
        background: #e0f2fe;
        box-shadow: 0 0 8px rgba(186, 230, 253, 0.8);
        animation: twinkle 4.2s ease-in-out infinite;
    }

    .s1 { top: 14%; left: 16%; animation-delay: 0s; }
    .s2 { top: 18%; left: 76%; animation-delay: 1.2s; }
    .s3 { top: 36%; left: 89%; animation-delay: 2.1s; }
    .s4 { top: 11%; left: 50%; animation-delay: 0.6s; }
    .s5 { top: 58%; left: 14%; animation-delay: 1.7s; }
    .s6 { top: 76%; left: 72%; animation-delay: 2.8s; }

    @keyframes driftSlow {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50%      { transform: translateY(-16px) rotate(5deg); }
    }

    .accent-icon {
        position: absolute;
        opacity: 0.13;
        filter: drop-shadow(0 6px 14px rgba(0, 0, 0, 0.35));
        animation: driftSlow 10s ease-in-out infinite;
    }

    .a-compass { bottom: 12%; left: 6%; font-size: 3.1rem; }
    .a-pin     { top: 22%; right: 8%; font-size: 1.9rem; animation-delay: 1.4s; }

    [data-testid="stMainBlockContainer"] {
        position: relative;
        z-index: 1;
        background: rgba(6, 18, 28, 0.68);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(186, 230, 253, 0.14);
        border-radius: 24px;
        padding: 2rem 2.2rem;
        margin-top: 1.25rem;
        box-shadow:
            0 24px 50px rgba(0, 0, 0, 0.38),
            inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }

    @media (prefers-reduced-motion: reduce) {
        .stApp, [data-testid="stAppViewContainer"], .css-cloud,
        .plane-wrap, .star, .accent-icon {
            animation: none !important;
        }
    }
    </style>

    <div class="travel-bg-layer">
        <div class="horizon-route"></div>
        <div class="css-cloud c1"></div>
        <div class="css-cloud c2"></div>
        <div class="css-cloud c3"></div>
        <div class="css-cloud c4"></div>
        <div class="star s1"></div>
        <div class="star s2"></div>
        <div class="star s3"></div>
        <div class="star s4"></div>
        <div class="star s5"></div>
        <div class="star s6"></div>
        <div class="plane-wrap p1">
            <span class="contrail"></span>
            <span class="plane-icon">🛫</span>
        </div>
        <div class="plane-wrap p2">
            <span class="contrail"></span>
            <span class="plane-icon">🛫</span>
        </div>
        <span class="accent-icon a-compass">🧭</span>
        <span class="accent-icon a-pin">📍</span>
    </div>
    """,
    unsafe_allow_html=True,
)


st.caption("✈️ Your personal Trip Planner Assistant")

col_1, col_2 = st.columns(2)

with col_1:
    name = st.text_input("👤 Enter Your name : ", placeholder = "eg. Sai")
    
    location = st.text_input('📍 Your Current Location ', placeholder = "eg. Pune")

    destination = st.text_input("🗺️ Where do you want to travel ?", placeholder = "eg. Delhi")
    

with col_2:
    
    date = st.date_input("📆 Date of travel", format="DD.MM.YYYY")
    
    day = st.number_input("⏳ Trip Duration (Days) ", min_value= 1, max_value=30)
    
    go_with = st.radio("🧳 Select the trip plan for ",["👨‍👩‍👧‍👦 Family", "🧑‍🤝‍🧑 Friends", "🧍 Solo"], horizontal = True)

if go_with == "Solo":
    member = 1
else:
    member = st.slider("👥 Number of Travelers", 2, 10, 2)

col1, col2 = st.columns(2)
with col1:
    buguet = st.number_input("💵 Total Budget for Trip In Rs.", min_value = 100)
with col2:
    language = st.selectbox("🌐 Select Language :", ["English", "Marathi", "Hindi", "Hinglish"], index=None ,placeholder="Choose language for responce")

prompt = (f"""You are the Assistant and make Trip palan for {name}, so plan Trip {destination} from {location} for {day} with {go_with}
and no. person on trip {member} their Total buguet having {buguet}rs, in profetional manar you planed the trip and 
near the {destination} place also suggest  they cover in  {day} with time line ok answer give in {language} 
give answer in perfect manner and object orinted information give ok""")

c1, c2, c3 = st.columns([3,1,3])
with c2:
    button = st.button("Plan Trip", type="primary")

if button:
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




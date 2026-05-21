import streamlit as st
import json

from ai.recommender import recommend_destinations
from ai.prompts import build_prompt
from ai.llm_service import generate
from ai.parser import extract_json, validate_itinerary

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Trip Architect India",
    page_icon="🧭",
    layout="wide"
)

# ---------------- CLEAN DARK THEME ----------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif;
}

/* Background */
.stApp {
    background: #0b0f1a;
    color: white;
}

/* Title */
.title {
    font-size: 3rem;
    font-weight: 800;
    margin-bottom: 0;
}

.subtitle {
    color: #a1a1aa;
    margin-bottom: 20px;
}

/* Card */
.card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    padding: 18px;
    border-radius: 16px;
    margin-bottom: 12px;
}

/* Button */
div.stButton > button {
    width: 100%;
    background: #22c55e;
    color: white;
    font-weight: 700;
    border-radius: 12px;
    padding: 0.8rem;
    border: none;
}

div.stButton > button:hover {
    background: #16a34a;
}

/* 🚆 TRAIN ANIMATION */
.train-bg {
    position: fixed;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 120px;
    overflow: hidden;
    z-index: -1;
}

.track {
    position: absolute;
    bottom: 0;
    width: 100%;
    height: 6px;
    background: repeating-linear-gradient(
        90deg,
        #444 0px,
        #444 20px,
        #222 20px,
        #222 40px
    );
}

.train {
    position: absolute;
    font-size: 42px;
    bottom: 12px;
    animation: moveTrain 10s linear infinite;
}

@keyframes moveTrain {
    0% { transform: translateX(-200px); }
    100% { transform: translateX(120vw); }
}

</style>
""", unsafe_allow_html=True)

# ---------------- TRAIN BACKGROUND ----------------
st.markdown("""
<div class="train-bg">
    <div class="track"></div>
    <div class="train">🚆</div>
</div>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<div class="title">🧭 AI Trip Architect</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">India-first AI travel planner with smart itineraries 🇮🇳</div>', unsafe_allow_html=True)

# ---------------- LAYOUT ----------------
left, right = st.columns([1, 1.3])

# ---------------- INPUT ----------------
with left:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("🎯 Trip Setup")

    budget = st.slider("Budget (₹)", 3000, 100000, 15000)
    days = st.slider("Days", 1, 15, 3)

    destination_type = st.selectbox(
        "Destination Type",
        ["Hill Station", "Beach", "Adventure", "Heritage", "Spiritual", "Nature"]
    )

    transport = st.radio("Transport", ["Train", "Bus", "Flight", "Any"])

    generate = st.button("🚀 Generate AI Plan")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- OUTPUT ----------------
with right:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("🧠 AI Itinerary Output")

    if generate:

        user_data = {
            "budget": budget,
            "days": days,
            "destination_type": destination_type,
            "transport": transport
        }

        # ---------------- RECOMMENDATION LAYER ----------------
        recommendations = recommend_destinations(budget, destination_type)

        # ---------------- PROMPT ----------------
        prompt = build_prompt(user_data, recommendations)

        # ---------------- LLM ----------------
        raw_output = generate(prompt)

        # ---------------- PARSE ----------------
        data = extract_json(raw_output)

        if not validate_itinerary(data):
            st.error("AI returned invalid structure")
            st.code(raw_output)
        else:
            st.success("Trip generated successfully ✨")

            # DESTINATION
            st.markdown(f"""
            <div class="card">
                <h3>📍 {data['destination']}</h3>
                <p>{data.get('summary','')}</p>
            </div>
            """, unsafe_allow_html=True)

            # BUDGET
            b = data.get("budget_breakdown", {})
            st.markdown(f"""
            <div class="card">
                <h4>💰 Budget Breakdown</h4>
                <p>Stay: {b.get("stay")}</p>
                <p>Food: {b.get("food")}</p>
                <p>Transport: {b.get("transport")}</p>
                <p>Activities: {b.get("activities")}</p>
            </div>
            """, unsafe_allow_html=True)

            # DAYS
            for d in data.get("days", []):
                st.markdown(f"""
                <div class="card">
                    <h4>Day {d.get("day")}</h4>
                    <p>🌅 Morning: {d.get("morning")}</p>
                    <p>🌤️ Afternoon: {d.get("afternoon")}</p>
                    <p>🌙 Evening: {d.get("evening")}</p>
                    <p>🍜 Food: {d.get("food")}</p>
                    <p>🏨 Stay: {d.get("stay")}</p>
                    <p>💰 Cost: {d.get("cost")}</p>
                </div>
                """, unsafe_allow_html=True)

    else:
        st.info("Set preferences and generate your AI travel plan ✨")

    st.markdown('</div>', unsafe_allow_html=True)
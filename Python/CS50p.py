import streamlit as st
import pandas as pd
import os
import time
import random

# --- FIX: FORCE FILE TO DESTINATION FOLDER ---
# This finds the exact directory where your day_1.py file is sitting
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
BASELINE_FILE = os.path.join(DATA_DIR, "baseline.csv")

# Create the data directory right next to this script
os.makedirs(DATA_DIR, exist_ok=True)

# Build the spreadsheet with headers if it doesn't exist
if not os.path.exists(BASELINE_FILE) or os.path.getsize(BASELINE_FILE) == 0:
    columns = [
        "Student_ID", "Morning_Energy", "Late_Morning_Energy", "Afternoon_Energy", 
        "Early_Evening_Energy", "Late_Evening_Energy", "Night_Energy", "Reaction_Baseline_MS"
    ]
    pd.DataFrame(columns=columns).to_csv(BASELINE_FILE, index=False)


# --- SURFACE VIEW PROPERTIES ---
st.set_page_config(page_title="Project Heartven Setup", page_icon="🧠", layout="centered")

st.title("🧠 Project Heartven: Phase 1 Setup")
st.markdown("""
*IRIS National Science Fair Independent Research Initiative*  
**Onboarding Protocol:** Mapping your baseline perceived-energy profile $E(t)$.
""")
st.divider()

# --- 1. ENTITY REGISTRATION PORT ---
st.subheader("1. Participant Identification")
student_id = st.text_input("Enter your assigned Anonymous Token ID (e.g., HEART_685):").strip().upper()

if student_id:
    st.success(f"Token Identification Confirmed: {student_id}")
    st.divider()
    
    # --- 2. VECTOR PROFILE LOGGING ---
    st.subheader("2. Individualized Perceived-Energy Profile $E(t)$")
    st.caption("Rate your typical alertness/focus level during these windows on a scale of 1 (Brain Fog) to 5 (Peak Focus):")
    
    morn = st.slider("Morning Window (06:00 - 09:00)", 1, 5, 3, key="s_morn")
    l_morn = st.slider("Late Morning Window (09:00 - 12:00)", 1, 5, 3, key="s_lmorn")
    aft = st.slider("Afternoon Window (12:00 - 15:00)", 1, 5, 3, key="s_aft")
    e_eve = st.slider("Early Evening Window (15:00 - 18:00)", 1, 5, 3, key="s_eeve")
    l_eve = st.slider("Late Evening Window (18:00 - 21:00)", 1, 5, 3, key="s_leve")
    night = st.slider("Night Window (21:00 - 00:00)", 1, 5, 3, key="s_nit")
    
    st.divider()
    
    # --- 3. REACTION TIMING COVARIATE CALIBRATION ---
    st.subheader("3. Establish Cognitive Latency Baseline")
    st.markdown("""
    **Instructions:** Click 'Arm System Test'. Wait. The moment you see the big green **'GO!'** indicator button flash below, hit it immediately. 
    """)
    
    # Initialize UI memory clocks to shield from sleep lag
    if 'rx_status' not in st.session_state: st.session_state.rx_status = "idle"
    if 'target_trigger_time' not in st.session_state: st.session_state.target_trigger_time = 0
    if 'verified_latency' not in st.session_state: st.session_state.verified_latency = None

    if st.session_state.rx_status == "idle":
        if st.button("🏁 Arm System Test", key="arm_btn"):
            # Set a target timestamp in the future (2 to 4 seconds from now)
            st.session_state.target_trigger_time = time.time() + random.uniform(2.0, 4.0)
            st.session_state.rx_status = "primed"
            st.session_state.verified_latency = None
            st.rerun()

    if st.session_state.rx_status == "primed":
        current_time = time.time()
        if current_time < st.session_state.target_trigger_time:
            st.warning("⚠️ Preparing system matrices... Keep your mouse cursor steady...")
            time.sleep(0.1) # Safe, small background tick interval
            st.rerun()
        else:
            st.session_state.rx_status = "fire_window"
            st.rerun()

    if st.session_state.rx_status == "fire_window":
        if st.button("🟢 🔥 !!! GO !!! 🔥 🟢", type="primary", key="go_target_btn"):
            click_timestamp = time.time()
            # Calculate precise duration delta since target timestamp passed
            delta_ms = (click_timestamp - st.session_state.target_trigger_time) * 1000
            st.session_state.verified_latency = round(delta_ms, 2)
            st.session_state.rx_status = "idle"
            st.rerun()

    # Apply your defensive data constraints to intercept errors
    if st.session_state.verified_latency is not None:
        if st.session_state.verified_latency < 150:
            st.warning(f"Score: {st.session_state.verified_latency} ms. Probable anticipation error detected. Please test again.")
            st.session_state.verified_latency = None
        elif st.session_state.verified_latency > 2000:
            st.warning(f"Score: {st.session_state.verified_latency} ms. Timeout crossed (>2s). Please re-test without distractions.")
            st.session_state.verified_latency = None
        else:
            st.metric(label="Calibrated Latency Baseline", value=f"{st.session_state.verified_latency} ms")
            
    st.divider()
    
    # --- 4. DATA SAVE EXECUTION ---
    if st.button("🔒 Lock Baseline Data Profile", type="primary", key="commit_profile_btn"):
        if st.session_state.verified_latency is None:
            st.error("Submission Interrupted: A valid cognitive baseline calibration metric is required.")
        else:
            profile_entry = {
                "Student_ID": student_id,
                "Morning_Energy": morn,
                "Late_Morning_Energy": l_morn,
                "Afternoon_Energy": aft,
                "Early_Evening_Energy": e_eve,
                "Late_Evening_Energy": l_eve,
                "Night_Energy": night,
                "Reaction_Baseline_MS": st.session_state.verified_latency
            }
            
            # Save matrix row locally while ensuring entities cannot double-register
            df = pd.read_csv(BASELINE_FILE)
            updated_df = pd.concat([df, pd.DataFrame([profile_entry])], ignore_index=True)
            updated_df.drop_duplicates(subset=["Student_ID"], keep="last", inplace=True)
            updated_df.to_csv(BASELINE_FILE, index=False)
            
            st.balloons()
            st.success("Profile mapped! Data queued locally in inactive staging cache pending authorized review board confirmation.")
            st.session_state.verified_latency = None # Flush active runtime buffer
            
else:
    st.info("⚠️ Access Restricted: Please enter your anonymous identifier code parameter to mount profile configuration controls.")

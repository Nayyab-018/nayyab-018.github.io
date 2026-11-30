import streamlit as st

st.set_page_config(page_title="Nayyab Faisal | Portfolio", page_icon="🎓", layout="wide")

st.title("Nayyab Faisal")
st.subheader("Aspiring CS, AI & Engineering Undergraduate | IBM & HackerRank Certified")
st.write("Building practical Edge-AI, Semiconductor Inspection, Cybersecurity, and Cyber-Physical Systems from Wah Cantt, Pakistan.")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.link_button("🔬 Live Edge-WaferNet App", "https://edge-wafernet-6vxer4lhdge1ztcp2hcpc1.streamlit.app/", type="primary")
with col2:
    st.link_button("🇰🇷 Live K-EdgeAssist App", "https://k-edgeassist-bfknsapfxtdi5jef9qbjxi.streamlit.app/")
with col3:
    st.link_button("⚡ Live AI Microgrid App", "https://edge-ai-smart-solar-microgrid-autonomous-load-balancer-bewrkr6.streamlit.app/")
with col4:
    st.link_button("💻 GitHub Profile", "https://github.com/Nayyab-018")

st.divider()
st.header("Featured Projects")

top_c1, top_c2 = st.columns(2)
with top_c1:
    st.subheader("🔬 Edge-WaferNet: Semiconductor Wafer Defect Detector")
    st.write(
        "Ultra-compact Depthwise-Separable CNN (13,769 parameters | 34.03 KB) trained on 29,519 balanced "
        "64×64 silicon wafer maps (WM-811K dataset) across 9 fabrication defect classes, featuring standalone "
        "ONNX C++ benchmarking (0.0395 ms/wafer) and Grad-CAM spatial defect localization."
    )
    st.link_button("Live Wafer Inspector", "https://edge-wafernet-6vxer4lhdge1ztcp2hcpc1.streamlit.app/")
    st.link_button("View Repository", "https://github.com/Nayyab-018/Edge-WaferNet")

with top_c2:
    st.subheader("🇰🇷 K-EdgeAssist: Quantized Korean–English Assistant")
    st.write(
        "Edge-optimized Korean-to-English speech recognition and neural machine translation pipeline pairing "
        "INT8-quantized CTranslate2 Whisper-tiny ASR with MarianMT and a semiconductor domain terminology "
        "post-processor for CPU edge execution."
    )
    st.link_button("Live K-EdgeAssist App", "https://k-edgeassist-bfknsapfxtdi5jef9qbjxi.streamlit.app/")
    st.link_button("View Repository", "https://github.com/Nayyab-018/K-EdgeAssist")

row0_c1, row0_c2 = st.columns(2)
with row0_c1:
    st.subheader("⚡ Edge-AI Smart Solar Microgrid & Load Balancer")
    st.write(
        "Hardware-in-the-loop (HIL) cyber-physical system combining ATmega328P embedded C++ priority "
        "load-shedding firmware with a Random Forest grid-state classifier, Arrhenius battery degradation "
        "regressor, and constrained greedy power scheduler."
    )
    st.link_button("Live AI Dashboard", "https://edge-ai-smart-solar-microgrid-autonomous-load-balancer-bewrkr6.streamlit.app/")
    st.link_button("Live Wokwi Circuit", "https://wokwi.com/projects/481758745417832449")
    st.link_button("View Repository", "https://github.com/Nayyab-018/Edge-AI-Smart-Solar-Microgrid-Autonomous-Load-Balancer")

with row0_c2:
    st.subheader("🔋 AI Smart Battery Management System (BMS)")
    st.write(
        "End-to-end Smart BMS combining Arduino Uno C++ CC-CV charging and 10kΩ NTC thermistor thermal "
        "throttling (>42.0°C) with a Random Forest Regressor trained on 4,000 physics-informed cycles."
    )
    st.link_button("Live BMS App", "https://ai-smart-bms-charging-predictor-ixudssaqt27j42yvsxsudw.streamlit.app/")
    st.link_button("View Repository", "https://github.com/Nayyab-018/AI-Smart-BMS-Charging-Predictor")

row1_c1, row1_c2 = st.columns(2)
with row1_c1:
    st.subheader("🛡️ AI Phishing Detector & IoT Alert")
    st.write(
        "Random Forest classifier (97.42% benchmark accuracy on 11,055 URLs) paired with an Arduino Uno "
        "3D alert circuit (Red/Green LEDs + Piezo Buzzer) and a live Streamlit web app."
    )
    st.link_button("Live Phishing Detector", "https://ai-phishing-detector-zmzzh98wj52ty3x2cnhlyy.streamlit.app/")
    st.link_button("View Repository", "https://github.com/Nayyab-018/AI-Phishing-Detector")

with row1_c2:
    st.subheader("🧮 Project Euler Mathematical Programming")
    st.write(
        "Algorithmic Python solutions to Project Euler problems emphasizing number theory, combinatorics, "
        "Sieve of Eratosthenes, and O(1) closed-form mathematical optimization."
    )
    st.link_button("View Repository", "https://github.com/Nayyab-018/Project-Euler-Mathematical-Programming")

row2_c1, row2_c2 = st.columns(2)
with row2_c1:
    st.subheader("🧠 PyTorch CNN Image Classifier")
    st.write(
        "Custom Convolutional Neural Network built from scratch in PyTorch to classify 70,000 "
        "Fashion-MNIST images across 10 apparel categories."
    )
    st.link_button("View Repository", "https://github.com/Nayyab-018/PyTorch-CNN-Image-Classifier")

with row2_c2:
    st.subheader("⚽ AI in Soccer Match Analytics")
    st.write(
        "Zero-dependency trend tracker and Real Madrid ML match predictor built with Pandas, "
        "Matplotlib, and Scikit-Learn using Expected Goals (xG) and rolling metrics."
    )
    st.link_button("View Repository", "https://github.com/Nayyab-018/AI-in-Soccer-Analysis")

st.subheader("🐍 Python Mini-Projects & Automation")
st.write(
    "Collection of practical Python automation and logic projects, including a Smart Battery Health "
    "Charging Assistant and a Cyber-Vault Security Cracker."
)
st.link_button("View Repository", "https://github.com/Nayyab-018/Python-Mini-Projects")

st.divider()
st.header("Academic Excellence (FBISE Islamabad)")
st.info("**Higher Secondary School Certificate (Pre-Engineering):** Grade A1 — 894 / 1100 (81.27%)")
st.info("**Secondary School Certificate (Science Group):** Grade A1 — 1001 / 1100 (91.0%) | **150 / 150 in Computer Science**")

st.header("Verified Technical & Coding Credentials (2026)")
st.markdown("""
- **Sungkyunkwan University (SKKU — K-MOOC):** Korean Language Beginner Course (In Progress)
- **Problem Solving (Intermediate) Skill Certification** — HackerRank Verified (`ID: 6052B694565D` | Earned Nov 21, 2026 | [Verify Certificate](https://hackerrank.com))
- **Problem Solving (Basic) Skill Certification** — HackerRank Verified (`ID: 2132C26CA07A` | [Verify Certificate](https://www.hackerrank.com/certificates/2132c26ca07a))
- **Python (Basic) Skill Certification** — HackerRank Verified (`ID: FCB6EE2D3152` | [Verify Certificate](https://www.hackerrank.com/certificates/fcb6ee2d3152))
- **Getting Started with Generative AI** — IBM SkillsBuild (Credly Verified)
- **Cybersecurity Fundamentals** — IBM SkillsBuild (Credly Verified)
- **Enterprise Design Thinking Practitioner** — IBM SkillsBuild (Credly Verified)
- **Additional Coursework:** Machine Learning & Data Science in IBM watsonx, Foundations of AI, Applying AI, AI in Soccer
""")

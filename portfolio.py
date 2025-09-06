import streamlit as st
from datetime import date

# --- HEADER ---
st.set_page_config(page_title="Prabhakar Portfolio", layout="wide")
st.title("📂 Portfolio - Prabhakar K")
st.subheader("Electrical & Electronics Engineer | Control Panel Designer")

st.write("📧 kprabha842@gmail.com | 📞 +91 8122531994 | 🌍 Namakkal, TN")
st.markdown("[LinkedIn](https://www.linkedin.com/in/prabhakar-k12)")

# --- ABOUT ---
st.header("👤 About Me")
st.write("""
Experienced Electrical & Electronics Engineer with 8+ years in project
planning, electrical system design, commissioning, and maintenance.
Skilled in PLC control panel design, power analysis, automation, and
solar solutions.
""")

# --- EXPERIENCE ---
st.header("💼 Experience")
experience = {
    "Acrastyle Power India (2024–2025)": "Electrical Control Panel Designer – UK substation projects, AutoCAD wiring diagrams, BOM prep.",
    "Barry Wehmiller Design Group (2024)": "Electrical Control Panel Designer – UL508A panel design, schematics, layouts.",
    "Multitech Automations (2022–2024)": "Electrical Design Engineer – PLC-based panels, VFDs, servo systems, HMI/IoT.",
    "Dharanidar Spinning Mills (2018–2022)": "Maintenance Engineer – 22KV HT yard, DG sets, compressors, solar plant O&M."
}
for role, desc in experience.items():
    st.markdown(f"**{role}**")
    st.write(desc)

# --- SKILLS ---
st.header("⚡ Skills")
st.write("""
- AutoCAD, AutoCAD Electrical, Allen Bradley Tools
- UL508A Control Panel Design
- PLC, VFD, Servo Systems
- Energy Audits & Power Analysis
- Solar Plant Maintenance
- MS Visio, Power BI, ERP, AI Prompting
""")

# --- PROJECTS (Images) ---
st.header("📸 Portfolio Projects")
col1, col2 = st.columns(2)

with col1:
    st.image("2301777-500-rA-Model.jpg", caption="PLC Panel Internal Layout", use_container_width=True)

with col2:
    st.image("2301777-501-rA-Model.jpg", caption="Enclosure Front & Side Views", use_container_width=True)

# --- RESUME PDF ---
st.header("📑 Resume")
with open("RESUME 2025-26S.pdf", "rb") as pdf_file:
    PDFbyte = pdf_file.read()
st.download_button(label="📥 Download My Resume",
                   data=PDFbyte,
                   file_name="Prabhakar_Resume.pdf",
                   mime="application/pdf")

# --- FOOTER ---
st.write("---")
st.write(f"© {date.today().year} Prabhakar K | Portfolio")

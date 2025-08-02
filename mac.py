import streamlit as st
import pandas as pd
from datetime import datetime

st.title("🖧 MAC Address Table Simulator")

st.markdown("""
Simulates how a Layer 2 Ethernet switch learns MAC addresses and forwards frames.
""")

# Initialize session state for MAC table and logs
if "mac_table" not in st.session_state:
    st.session_state.mac_table = {}  # {mac: port}
if "logs" not in st.session_state:
    st.session_state.logs = []

# User input for Ethernet frame
st.header("🔧 Input Ethernet Frame")
with st.form("frame_input"):
    src_mac = st.text_input("Source MAC Address", "AA:BB:CC:DD:EE:01")
    dst_mac = st.text_input("Destination MAC Address", "AA:BB:CC:DD:EE:02")
    ingress_port = st.number_input("Ingress Port", min_value=1, max_value=48, value=1)
    submitted = st.form_submit_button("Send Frame")

if submitted:
    logs = st.session_state.logs
    mac_table = st.session_state.mac_table

    # Learning process
    learned = False
    if src_mac not in mac_table:
        mac_table[src_mac] = ingress_port
        logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] Learned {src_mac} on port {ingress_port}")
        learned = True
    elif mac_table[src_mac] != ingress_port:
        logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] Updated {src_mac} to port {ingress_port}")
        mac_table[src_mac] = ingress_port
        learned = True

    # Forwarding decision
    if dst_mac in mac_table:
        out_port = mac_table[dst_mac]
        if out_port == ingress_port:
            action = f"⚠️ Frame dropped (same ingress and destination port {out_port})"
        else:
            action = f"✅ Frame forwarded to port {out_port}"
    else:
        action = f"🔄 Destination unknown — Frame flooded to all ports except port {ingress_port}"

    logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] {action}")

    st.success(action)

# MAC address table display
st.header("📋 MAC Address Table")
if st.session_state.mac_table:
    df_mac = pd.DataFrame(
        [{"MAC Address": mac, "Port": port} for mac, port in st.session_state.mac_table.items()]
    )
    st.table(df_mac)
else:
    st.info("No MAC addresses learned yet.")

# Log output
st.header("🧾 Simulation Log")
for log in reversed(st.session_state.logs[-20:]):
    st.text(log)

# Clear/reset
if st.button("🔄 Reset Simulator"):
    st.session_state.mac_table = {}
    st.session_state.logs = []
    #st.experimental_rerun()
    st.rerun()
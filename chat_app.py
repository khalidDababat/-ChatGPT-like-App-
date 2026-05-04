
import streamlit as st
import time 
import random

st.title("My ChatGPT 💪")
   
def cnc_bot_answer(user_prompt: str):

    p = user_prompt.lower()
    
    if "hello" in p or "hi" in p:
        return "Hello! I'm CNC Bot, your assistant for all things CNC machining. How can I help you today?"
    if "cnc" in p:
        return "CNC stands for Computer Numerical Control. It is a machining process where machines are controlled by computer programs (G-code)."

    if "g-code" in p or "gcode" in p:
        return "G-code is the programming language used to control CNC machines. Common commands include G00 (rapid move), G01 (linear cut), G02/G03 (circular moves)."

    if "m-code" in p or "mcode" in p:
        return "M-codes control machine functions like spindle start/stop, coolant, and tool change. Example: M03 starts spindle clockwise, M05 stops spindle."

    if "feed rate" in p:
        return "Feed rate is the speed at which the cutting tool moves through the material. It is usually written as F value in G-code."

    if "spindle speed" in p or "rpm" in p:
        return "Spindle speed (RPM) is how fast the spindle rotates. It affects surface finish, tool life, and cutting performance."

    if "tool" in p and "change" in p:
        return "Tool change in CNC is usually done using T codes. Example: T01 selects tool 1, and M06 performs tool change."

    if "axis" in p:
        return "CNC machines typically use axes like X, Y, and Z. Some advanced machines have A, B, C rotational axes."

    if "lathe" in p:
        return "A CNC lathe rotates the workpiece while the tool cuts. It is mainly used for cylindrical parts."

    if "milling" in p:
        return "CNC milling uses a rotating cutting tool to remove material. It is used for slots, pockets, drilling, and complex shapes."

    return "I can help you with CNC topics مثل G-code, M-code, spindle speed, feed rate, milling, turning. Ask me any CNC question."

def response_generator(user_prompt): 
    response = cnc_bot_answer(user_prompt)
    
    for word in response.split():
        yield word + " "
        time.sleep(0.05) 



if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("Ask me anything!"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
         response = st.write_stream(response_generator(prompt))

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})





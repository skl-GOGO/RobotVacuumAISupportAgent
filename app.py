import  streamlit as st
import time

from agent.react_agent import ReactAgent

st.title("扫地机器人智能客服")

st.divider()

if "agent" not in st.session_state:
    st.session_state["agent"]=ReactAgent()

if "message" not in st.session_state:
    st.session_state["message"]=[]

for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])

#用户输入
prompt=st.chat_input()

if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role" : "user" , "content":prompt})

    response_messages=[]
    with st.spinner("思考中。。。。。"):
        res_stream=st.session_state["agent"].execute_stream(prompt)
        def capture(generator,cache_list):
            for i in generator:
                cache_list.append(i)
                yield i
            for a in i:
                time.sleep(1)
                yield a

        st.chat_message("assistant").write(capture(res_stream,response_messages))
        st.session_state["message"].append({"role" : "assistant","content":res_stream[-1]})
        st.rerun()
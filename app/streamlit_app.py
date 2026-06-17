import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="HR Knowledge Assistant",
    page_icon="🤖"
)

st.title("🤖 HR Knowledge Assistant")

# Login section
if "token" not in st.session_state:
    st.session_state.token = None

if st.session_state.token is None:

    st.subheader("Login")

    username = st.text_input(
        "Username"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        response = requests.post(
            f"{API_URL}/v1/login",
            data={
                "username": username,
                "password": password
            }
        )

        if response.status_code == 200:

            token = response.json()[
                "access_token"
            ]

            st.session_state.token = token

            st.success(
                "Login Successful"
            )

            st.rerun()

        else:
            st.error(
                "Invalid Credentials"
            )

else:

    st.success("Logged In")

    question = st.text_input(
        "Ask HR Question"
    )

    if st.button("Ask"):

        response = requests.post(
            f"{API_URL}/v1/chat",
            headers={
                "Authorization":
                f"Bearer {st.session_state.token}"
            },
            json={
                "question": question
            }
        )

        if response.status_code == 200:

            data = response.json()

            st.subheader("Answer")

            st.write(
                data["answer"]
            )

            st.subheader(
                "Source Citations"
            )

            for citation in data[
                "citations"
            ]:

                st.expander(
                    citation["source"]
                ).write(
                    citation["content"]
                )

        else:

            st.error(
                response.text
            )
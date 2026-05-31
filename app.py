import streamlit as st

st.set_page_config(
    page_title="Special Gift",
    page_icon="❤️",
    layout="centered"
)

if "page" not in st.session_state:
    st.session_state.page = 1

def next_page():
    st.session_state.page += 1

page = st.session_state.page

# PAGE 1
if page == 1:

    st.markdown(
        """
        <h1 style='text-align:center;color:#ff1493'>
        🎁 Special Gift For World's Most Beautiful Girl 🎁
        </h1>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")
    st.write("Click below ❤️")

    st.button("➡ Next", on_click=next_page)

# PAGE 2
elif page == 2:

    st.title("❤️ Happy Birthday AKSHITA RAWAT ❤️")

    st.write("""
I know things aren't good between us from couple of days but who I am
without trying again and again till last breath.

Oh! come on yaar I am afterall a AKSHUPAGLU.

Some might think you are a psycho.
Some might think you are very rude and show random mood swings.
Some might think that you are too easy to manipulate.

Even you also think same about yourself.

But this isn't true.

You are that part who completes a person,
makes their life adventurous, thrilling and happy like mine.

Now I couldn't imagine a day without your message.

You are not simple.
You are special.

And so is your birthday.

So this is a special effort from your engineer.

❤️ HAPPY BIRTHDAY MANGU ❤️
""")

    st.button("➡ Next", on_click=next_page)

# PAGE 3
elif page == 3:

    st.title("✨ The Most Beautiful Girl ✨")

    st.image("akshu.jpg", use_container_width=True)

    st.button("➡ Next", on_click=next_page)

# PAGE 4
elif page == 4:

    st.title("🎮 Let's Play Some Questions")

    st.write(
        "Let's play some questions and let me know if I am able to know you or not in this time."
    )

    st.subheader("1. What is Akshu's favourite color?")

    if st.button("Blue"):
        st.success(
            "Heheh mujhe pata hai wo Blue hai 😎 Don't worry tum sabme beautiful lagogi ❤️"
        )

    if st.button("Black"):
        st.success(
            "Heheh mujhe pata hai wo Blue hai 😎 Don't worry tum sabme beautiful lagogi ❤️"
        )

    if st.button("Red"):
        st.success(
            "Heheh mujhe pata hai wo Blue hai 😎 Don't worry tum sabme beautiful lagogi ❤️"
        )

    st.divider()

    st.subheader("2. What is Akshu's favourite food?")

    if st.button("Rasmalai"):
        st.info(
            "Mujhe pata hai all three tumhari favourite hain 😆 par mujhe lagta hai tum more of Dahi Wale Golgappe paglu ho ❤️"
        )

    if st.button("Dahi Wale Golgappe"):
        st.info(
            "Mujhe pata hai all three tumhari favourite hain 😆 par mujhe lagta hai tum more of Dahi Wale Golgappe paglu ho ❤️"
        )

    if st.button("White Rasgulle"):
        st.info(
            "Mujhe pata hai all three tumhari favourite hain 😆 par mujhe lagta hai tum more of Dahi Wale Golgappe paglu ho ❤️"
        )

    st.divider()

    st.subheader("3. What makes Akshu special?")

    if st.button("Her Mood Swings"):
        st.success(
            "Iska jawab toh ek hi hai 😎 Her admirer Tannu ❤️ Bro isme toh full marks milenge."
        )

    if st.button("Her Anger"):
        st.success(
            "Iska jawab toh ek hi hai 😎 Her admirer Tannu ❤️ Bro isme toh full marks milenge."
        )

    if st.button("Her Admirer Tannu"):
        st.success(
            "Iska jawab toh ek hi hai 😎 Her admirer Tannu ❤️ Bro isme toh full marks milenge."
        )

    st.button("➡ Next", on_click=next_page)

# PAGE 5
elif page == 5:

    st.balloons()

    st.title("🎂 HAPPY BIRTHDAY 🎂")

    st.markdown(
        """
### ❤️ It's your day

Enjoy and make most of it.

Bhot sara khao

Aur bhot sara khao 😆

And most important...

# HASTI RAHO ❤️

### From Your Engineer 💝
"""
    )

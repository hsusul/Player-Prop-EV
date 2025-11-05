import streamlit as st
import pandas as pd
from utils import implied_prob, expected_value


#this is the streamlit page setup
st.set_page_config(page_title="Player Prop EV Dashboard", layout="wide")
st.title("🏀 Player Prop Expected Value Dashboard")

#file ipload for player prosp or a default set csv
uploaded = st.file_uploader("Upload your props CSV", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded)
else:
    df = pd.read_csv("data/props.csv")

#wager input default is 1
wager = st.slider("Select you wager amount ($):", 1, 100, 10)

#ev calculations
df["ImpliedProb"] = df["Odds"].apply(implied_prob)
df["EV"] = df.apply(lambda x: expected_value(x["MyProb"], x["Odds"], wager), axis=1)
df["Edge"] = df["MyProb"] - df["ImpliedProb"]
df["ROI%"] = (df["EV"] / wager) * 100


#display
st.subheader("📊 Expected Value Table")
st.dataframe(
    df[["Player", "Prop", "Odds", "MyProb", "ImpliedProb", "Edge", "EV", "ROI%"]]
    .sort_values("EV", ascending=False)
    .style.format({
        "MyProb": "{:.2%}",
        "ImpliedProb": "{:.2%}",
        "Edge": "{:.2f}%",
        "EV": "${:.2f}",
        "ROI%": "{:.2f}%"
    })
)

# bar charts of evs
st.subheader("📈 EV by Player")
st.bar_chart(df.set_index("Player")["EV"])

#summary stats
st.sidebar.subheader("Summary")
st.sidebar.write(f"Average EV per bet: ${df['EV'].mean():.2f}")
st.sidebar.write(f"Average ROI: {df['ROI%'].mean():.2f}%")
st.sidebar.write(f"Positive EV bets: {(df['EV'] > 0).sum()} / {len(df)}")


import streamlit as st
from controls import controls
from engine import simulate

st.set_page_config(page_title="Option lab",layout="wide")
st.caption("OPTION LAB   /   20    •    ONE YEAR    /    STRIKE 100")
st.title("How close is the estimate?")
st.write("Compare a European put with its Black–Scholes price, then change the exercise and payoff rules.")
args,_=controls(dict(seed=("Seed",0,99999,20,1),spot=("Spot",60,150,100,1),vol=("Volatility (%)",10,50,20,1),
    rate=("Rate (%)",0,10,5,1),barrier=("Knockout level",1,150,75,1),paths=("Paths per sample",1000,50000,12000,1000)))
key=tuple(args.items())
if st.session_state.get("price_key")!=key:
    st.session_state.pricing=simulate(**args,monitor=True)
    st.session_state.price_key=key
p,d,x,monitoring=st.session_state.pricing
for col,label,value in zip(st.columns(3),["Analytic put","American tree","Monthly LSM"],[p,x.Price.iloc[0],x.Price.iloc[1]]):
    col.metric(label,f"{value:.4f}")
st.subheader("Absolute pricing error")
z=d.copy()
z["Level"]=z.groupby("Method").cumcount()+1
st.line_chart(z.pivot(index="Level",columns="Method",values="Error").abs(),height=225)
st.caption("Each level doubles the steps or paths. Monte Carlo error can increase even as its standard error falls.")
st.subheader("Speed and convergence")
st.caption("Timings reflect the last calculation. Change an input to run a new scenario.")
st.dataframe(d,hide_index=True)
st.subheader("Exercise and path dependence")
st.dataframe(x)
st.caption("Monthly exercise uses separate training and test paths. Barrier checks include inception. Asian averaging excludes inception. SE is simulation standard error.")
st.download_button("Download method comparison",d.to_csv(index=False),"convergence.csv")
st.subheader("What does monitoring cost?")
st.write("Each schedule knocks out the put at inception or on a scheduled price at or below the barrier. More checks can only reduce its value on these common paths.")
st.dataframe(monitoring,hide_index=True)
st.caption("Hit share ranges from 0 to 1. Removed value is the discounted European payoff lost to knockout. Paired SE measures simulation noise in this loss. Unobserved hits remain possible between checks.")
if (monitoring["Hit share"]==0).any():
    st.info("No observed hits for at least one schedule. Zero sampled loss does not rule out rare events.")
st.download_button("Download monitoring comparison",monitoring.assign(**args).to_csv(index=False),"monitoring.csv")

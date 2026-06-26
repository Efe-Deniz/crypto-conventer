import requests
import streamlit as st


COIN_BASE_URL="https://api.coinlore.net/api/tickers/"

#sayfa yapısı
st.set_page_config(
    page_title="Coin Converter",
    page_icon="₿",
    layout="wide"
)

resp=requests.get(COIN_BASE_URL)
if resp and resp.status_code == 200:
    data=resp.json().get("data",[])
else:
    st.error("API'ye ulaşılamadı!!")
    st.stop()


coin_map:dict[str,dict]={}
for coin in data:
    price_usd=coin.get("price_usd")
    if price_usd:
        price=float(price_usd)
        if price>0:
            coin_map[coin["symbol"]]=coin
    else:
        price=0.0

symbol:list[str]=sorted(coin_map.keys())
st.title("Coin Converter")
col1,col2,col3=st.columns([2,1,2])

with col1:
   from_symbol=st.selectbox(
       "Kaynak Coin",
       options=symbol,
       key="from_symbol"
   )

with col2:
    st.write("")
    st.write("➡️")

with col3:
    to_symbol=st.selectbox(
        "Hedef Coin",
        options=symbol,
        key="to_symbol"
    )
amount = st.number_input(
    "Miktar",
    min_value=0.0,
    value=1.0,
    step=0.01,
    format="%.6f"
)

from_price=float(coin_map[from_symbol]["price_usd"])
to_price=float(coin_map[to_symbol]["price_usd"])
value=amount * from_price
usd_result=0
if to_price !=0:
    usd_result=value / to_price
else:
    usd_result=0.0

st.divider()#çizgi çizmek için
#büyük ve belirgin göstermek için st.metric() kullanacaz
st.metric(
    label=f"{amount:.2f} {from_symbol}",
    value=f"{usd_result:.2f} {to_symbol}"
)

col_source,col_goals=st.columns(2)
with col_source:
    st.metric(
        label=f"1 {from_symbol} fiyatı",
        value=f"💰{from_price:.2f}"
    )
with col_goals:
    st.metric(
        label=f"1 {to_symbol} fiyatı",
        value=f"💰 {to_price:.2f}"
    )
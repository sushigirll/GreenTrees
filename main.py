import streamlit as st

st.title("GreenTrees")
st.header("Annual Emissions")
st.subheader("Sector Emissions Overuse Checker")

sector = st.selectbox("Sector", [
    "Transportation",
    "Electric Power",
    "Manufacturing",
    "Agriculture",
    "Buildings",
    "Other"
])

company_emissions = st.number_input("State your carbon dioxide emissions:", 0,)

if company_emissions == 0:
    st.info("Company emissions set to 0 — results may not be meaningful.")

import time

with st.spinner("Analyzing"):
    time.sleep(1)

sector_weights = {
    "Transportation": 16,
    "Electric Power": 25,
    "Manufacturing": 25,
    "Agriculture": 18,
    "Buildings": 5,
    "Other": 11
}

total = sum(sector_weights.values())
sector_factor = sector_weights[sector] / total

global_baseline = 100000  ##this is an estimate/guess##

expected_emissions = sector_factor * global_baseline
ratio = company_emissions / expected_emissions
overuse_percent = (ratio - 1) * 100
score = max(0, min(100, round(100 / ratio)))

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Sustainability Score", round(score))

with col2:
    st.metric("Overuse Percentage", f"{overuse_percent:.2f}%")

with col3:
    st.metric("Expected Emissions for Sector:", round(expected_emissions, 2))

st.bar_chart({
    "Company": [company_emissions],
    "Expected": [expected_emissions]
})

if ratio > 1.5:
    st.info(f"""
    Your emissions: {company_emissions}  
    Overuse: {overuse_percent:.2f}%  
    Status: Above expected levels
    """)
    st.error("Critical Overuse!")
    st.write("Your company has to lower emissions! Officials will be deployed to your region within two weeks.")

    city = st.selectbox("Pick your company's city", [
        "Raleigh",
        "London",
        "Quebec",
        "San Francisco",
        "New Delhi"
])
    if city == "Raleigh":
        st.write("Solar panels would greatly support your business! While initial costs are high, your business won't have to pay for energy ever again afterwards. Additionally, it also supports the environment.")
    elif city == "London":
        st.write("London's winds can help your business by generating energy with wind turbines! Offshore or hilly areas are perfect to install them. Nevermind the aesthetic, your business and the ecosystem will only profit!")
    elif city == "Quebec":
        st.write("Huge rivers that are glacier fed from mountains support a perfect energy source: hydropower! Installing fish transport tubes support migration too!")
    elif city == "San Francisco":
        st.write("San Francisco is close to the largest geothermal field: The Geysers. Geothermal energy is renewable and safe for both your business and the flora and fauna!")
    elif city == "New Delhi":
        st.write("Solar panels would work in New Delhi because of how the Sun always shines here! Initial cost can be high, but maintenance barely adds to the budget and the real savings are with saving the ecosystem!")
    else:
        st.write("I'm sorry, our system isn't developed to give you an answer. Send us an email at greentrees.global@gmail.com")
elif ratio > 1:
    st.warning("Slight Overuse! Stay cautious, officials will contact your company within a month to develop a plan.")
else:
    st.success("Within Safe Range. Your company is in the clear!")



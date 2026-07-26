#Tip & Bill Splitter Calculator
import streamlit as st
st.set_page_config(
    page_title='Tip & Bill Splitter Calculator',
    page_icon='🧾',
    layout='centered'
)
st.title('🧾 Tip & Bill Splitter Calculator')
#User Input Controls
st.subheader("Bill Details")
#Input for total bill amount
bill_amt = st.number_input(
    'Total Bill Amount:',min_value=0.0,value=75.50,step=1.00,format='%.2f'
)
#Slider for tip percentage
tip_percentage = st.slider(
    'Tip Percentage:',min_value=0,max_value=50,value=15,step=1
)
#Number selector for splitting people
num_people = st.number_input(
    'Number of People Sharing:',min_value=1,max_value=50,value=3,step=1
)
#Calculation Logic
tip_amt = bill_amt * (tip_percentage/100)
total_with_tip = bill_amt + tip_amt
amount_per_person = total_with_tip/num_people if num_people>0 else 0
#Display the Result
st.markdown('---')
st.subheader('Payment Breakdown')
#Display metrics using Streamlit columns
col1,col2,col3 = st.columns(3)
with col1:
    st.metric(
        label="💰 Tip Amount",
        value=f"${tip_amt:.2f}"
    )

with col2:
    st.metric(
        label="🧾 Total Bill",
        value=f"${total_with_tip:.2f}"
    )

with col3:
    st.metric(
        label="👤 Per Person",
        value=f"${amount_per_person:.2f}"
    )

st.markdown("---")

st.success(
    f"Each person should pay **${amount_per_person:.2f}**."
)

st.info(
    f"Bill Amount: **${bill_amt:.2f}**\n\n"
    f"Tip ({tip_percentage}%): **${tip_amt:.2f}**\n\n"
    f"Total with Tip: **${total_with_tip:.2f}**"
)
# 1.Quick Unit & Currency Conversion Dashboard
# ‌Time: ~ 25 mins
# ‌Core Concepts: Selectboxes, dictionary mappings, conditional calculations
# ‌Description: A multi-category converter app handling lengths, weights, temperatures, and basic currencies, allowing users to select input/output units and instantly compute conversions.
#Unit & Currency Conversion Dashboard
import streamlit as st
st.set_page_config(
    page_title='Unit & Currency Conversion Dashboard',
    page_icon='💱',
    layout='centered'
)
st.title('💱 Unit & Currency Conversion Dashboard')
category = st.selectbox(
    'Select Conversion Tool:',
    ['Length Convertor','Weight Convertor','Temperature Convertor','Currency Convertor']
)
st.markdown('---')
#Length Convertor

if category == 'Length Convertor':
    st.subheader('Length Conversion Tool')
    length_units = {
        'Meters(m)': 1.0,
        'Kilometers(km)':1000.0,
        'Centimeters(cm)': 0.01,
        'Milimeters(mm)':0.001,
        'Miles(mi)':1609.34,
        'Feet(ft)':0.3048,
        'Inches(in)':0.0254
    }
    col1,col2 = st.columns(2)
    with col1:
        from_unit = st.selectbox('From Unit:',list(length_units.keys()),key='l_from')
    with col2:
        to_unit = st.selectbox('To Unit:',list(length_units.keys()),key='l_to')
    amount = st.number_input('Enter Value to Convert',value=1.0,key='l_value')

    #calculation
    value_in_meters = amount * length_units[from_unit]
    result = value_in_meters / length_units[to_unit]
    st.success(
        f'**{amount:,.4f}{from_unit}** = **{result:,.4f}{to_unit}**'
    )
#Weight Convertor
if category == 'Weight Convertor':
    st.subheader('Weight Conversion Tool')
    weight_units = {
            'Grams(g)': 1.0,
            'Kilograms(kg)':1000.0,
            'Miligrams(mg)':0.001,
            'Pounds(lbs)':453.592,
            'Ounces(oz)':28.3495
        }
    col1,col2 = st.columns(2)
    with col1:
        from_unit = st.selectbox('From Unit:',list(weight_units.keys()),key='w_from')
    with col2:
        to_unit = st.selectbox('To Unit:',list(weight_units.keys()),key='w_to')
    amount = st.number_input('Enter Value to Convert',value=1.0,key='w_value')
    #Calculation
    value_in_grams = amount * weight_units[from_unit]
    result = value_in_grams / weight_units[to_unit]
    st.success(
        f'**{amount:,.4f}{from_unit}** = **{result:,.4f}{to_unit}**'
    )
#Temperature Conversion
if category == 'Temperature Convertor':
    st.subheader('Temperature Conversion Tool')
    temp_units = ['Celsius(*C)','Fahrenheit(*F)','Kelvin(K)']
    col1,col2 = st.columns(2)
    with col1:
            from_unit = st.selectbox('From Unit:',temp_units,key='t_from')
    with col2:
            to_unit = st.selectbox('To Unit:',temp_units,key='t_to')
    amount = st.number_input('Enter Temperature Value',value=25.0,key='t_value')
    def convert_temp(val,f_unit,t_unit):
         if f_unit == t_unit:
              return val
         #convert from unit to Celsius first
         if f_unit == 'Fahrenheit(*F)':
              celsius = (val - 32) * 5 / 9
         elif f_unit == 'Kelvin(K)':
              celsius = val - 273.15
         else:
              celsius = val
         #Convert Celsius to to_unit
         if t_unit == 'Fahrenheit(*F)':
              return (celsius * 9/5) + 32
         elif t_unit == 'Kelvin(K)':
              return celsius + 273.15
         else:
              return celsius
    result = convert_temp(amount,from_unit,to_unit)
    st.success(
         f'**{amount:,.2f}{from_unit}** = **{result:,.2f}{to_unit}**'
    )
#Currency Convertor
if category == 'Currency Convertor':
     st.subheader('Currency Conversion Tool')
     curr_rates = {
             'US Dollar(USD)': 1.0,
             'Euro(EUR)':0.92,
             'British Pounds(GBP)': 0.79,
             'Indian Rupee(INR)':83.12,
             'Japanese Yen(JPY)':155.50,
             'Australian Dollar(AUD)':1.52
         }
     col1,col2 = st.columns(2)
     with col1:
             from_curr = st.selectbox('From Unit:',list(curr_rates.keys()),key='c_from')
     with col2:
             to_curr = st.selectbox('To Unit:',list(curr_rates.keys()),key='c_to')
     amount = st.number_input('Enter Amount',value=100.0,key='c_value')
#Calculation
     amount_in_usd = amount / curr_rates[from_curr]
     result = amount_in_usd * curr_rates[to_curr]
     st.success(
         f'**{amount:,.2f}{from_curr}** = **{result:,.2f}{to_curr}**' 
     )
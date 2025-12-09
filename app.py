import streamlit as st
import pickle 
import numpy as np
with open ('lrmodel_sustainable.pkl','rb')as file:
    model = pickle.load(file)

st.title('sustaianability check!')
    
carbon_emissions  = st.number_input('carbon emission amount:',min_value = 0.0, format = '%f')
energy_output = st.number_input('enter the energy output generated:',min_value = 0.0,format= '%f')
renewability_index = st.number_input('enter the renewability index value:', min_value = 0.0,format = '%f')
cost_efficiency = st.number_input('Enter the cost efficiency:',min_value = 0.0,format = '%f')

if st.button('predict'):
    input_data= np.array([[carbon_emissions,energy_output,renewability_index,carbon_emissions]])
    prediction = model.predict(input_data)

    if prediction[0]==1:
        st.success('congrats!it is sustainable')
    else:
        st.info('it is not sustenable,need to improve')

import streamlit as st

st.sidebar.title("User Info")
st.sidebar.write("BMI Calculator App")

tab1, tab2,tab3 = st.tabs(["Calculator","Health Tips","About"])


with tab1:
    st.title("BMI Calculator")
    
    name = st.text_input("Enter your name")
    col1,col2 = st.columns(2)

    with col1:
        height = st.number_input("Enter your Height in meters")
        
    with col2:
        weight = st.number_input("Enter your weignt in kg")

    gender = st.sidebar.radio("Gender",["Male", "Female"])


    with st.expander("see detailed report"): 
            
            if height > 0 and height <3 and weight >0 and weight<1000:
                    bmi = weight / (height**2)
                    st.write(f"Name: {name}")
                    st.write(f"Gender: {gender}")
                    st.metric("Your BMI", round(bmi,2))

                    if bmi <= 18.5:
                        st.write("Weight Category: Underweight")

                    elif bmi <= 25:
                        st.write("Weight Category: Normal")

                    else:
                        st.write("Weight Category: Overweight")

            else:
                st.error("Please enter valid height and weight")


with tab3:
    st.title("About")
    st.write("This app calculates BMI.")
    st.write("Built using Streamlit.")

with tab2:
     
     if bmi<18.5:
          st.write("1.Please Eat more protein and more than your maintainance caloris\n 2.Do Weight Lifting  ")

     elif bmi <25:
          st.write("do nothing")
        
     else:
          st.write("do something")
          






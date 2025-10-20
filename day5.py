import streamlit as st
import pandas as pd
import numpy as np
import altair as alt

st.header("st.write")

st.write("Hello *world*, :sunglasses:")

st.write(12*34)

df2 = pd.DataFrame(
     np.random.randn(10, 3),
     columns=['a', 'b', 'c'])
c = alt.Chart(df2).mark_circle().encode(
     x='a', y='b', size='c', color='c', tooltip=['a', 'b', 'c']).properties(title="Graph")
st.write(c)




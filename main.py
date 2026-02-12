import streamlit as st #

st.title("소방점검 마스터")
st.header("펌프 성능시험 계산기")

st.write("펌프 명판에 적힌 값을 입력해주세요.")
h = st.number_input("정격 양정 (m)", value=100.0) # 양정 입력칸
q = st.number_input("정격 토출량 (L/min)", value=500.0) # 토출량 입력칸
if st.button("계산하기"):
    #체절운전 (유량 0, 양정 140% 이하)
    limit_h = h * 1.4

    #정격부하 (유량 100%, 양정 100% 이상)
    flow_150 = q * 1.5
    #최대부하 (유량 150%, 양정 65% 이상)
    min_h_150 = h * 0.65
    st.success(f"체절운전 시 양정은 {limit_h:.1f}m 이하여야 합니다.")
    st.info(f"정격운전 시 양정은 {h}m 이상이어야 합니다.")

    st.warning(f"과부하({flow_150:.1f} L/min) 운전시 양정은 {min_h_150:.1f}m 이상이어야 합니다.")
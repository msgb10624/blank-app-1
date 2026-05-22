import streamlit as str

# 웹페이지 제목 설정
st.title("🚚 배송비 안내 프로그램")
st.markdown("정기 회원은 배송비 면제! 그 외에는 3,000원의 배송비가 부과됩니다.")

st.divider()  # 구분선

# 1. 사용자 입력 (인터랙체인 컴포넌트 활용)
# 라디오 버튼을 활용해 y/n 입력을 직관적으로 받습니다.
is_member = st.radio("정기 회원입니까?", ("예 (Yes)", "아니오 (No)"))
total_price = st.number_input("주문 금액을 입력하세요 (원)", min_value=0, step=1000, value=0)

# 실행 버튼
if st.button("결제 금액 계산하기"):
    st.divider()
    
    # 2. 조건문 비교 및 배송비 계산
    if is_member == "예 (Yes)":
        st.success("✨ 정기 회원 혜택으로 배송비가 면제됩니다!")
        shipping_fee = 0
    else:
        st.info("🚚 일반 회원으로 배송비 3,000원이 부과됩니다.")
        shipping_fee = 3000
        
    final_price = total_price + shipping_fee
    
    # 3. 결과 출력 (st.metric을 사용하면 대시보드처럼 멋지게 나옵니다)
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="주문 금액", value=f"{total_price:,} 원")
    with col2:
        st.metric(label="최종 결제 금액 (배송비 포함)", value=f"{final_price:,} 원", delta=f"배송비 {shipping_fee:,}원")
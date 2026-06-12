import streamlit as st

# 1. 페이지 설정 (웹 브라우저 탭에 표시될 이름과 아이콘)
st.set_page_config(page_title="박물관 예매 시스템", page_icon="🏛️", layout="centered")

# 웹 화면 메인 제목
st.title("🏛️ 박물관 전시 예매 시스템")
st.markdown("원하는 전시를 선택하고 관람료를 입력해 주세요.")

st.divider() # 시각적인 구분선

# 2. 데이터 정의 (전시 메뉴와 가격)
menus = ("선사 시대 전시", "고려청자전시", "조선왕조 전시")
prices = (3000, 4000, 5000)

# 3. 메뉴판 출력 (st.dataframe을 활용해 깔끔한 표로 구성)
st.subheader("📋 전시 안내 및 요금")
menu_data = {
    "번호": [1, 2, 3],
    "전시 이름": menus,
    "가격 (원)": prices
}
st.dataframe(menu_data, hide_index=True, use_container_width=True)

st.divider() # 시각적인 구분선

# 4. 사용자 입력 받기 (위젯 활용)
st.subheader("🎟️ 예매하기")

# selectbox를 사용하여 사용자가 마우스로 편하게 고르게 합니다. (번호 오입력 방지)
choice_label = st.selectbox(
    "관람하실 전시를 선택하세요:", 
    [f"{i+1}. {menus[i]} ({prices[i]}원)" for i in range(3)]
)
# 선택된 항목에서 앞의 숫자만 쏙 빼서 인덱스로 활용합니다. (예: "1. 선사 시대..." -> 1)
choice = int(choice_label.split(".")[0])

# 돈 입력 위젯 (숫자만 입력 가능, 500원 단위 조정)
money = st.number_input("지불할 금액을 입력하세요 (원):", min_value=0, step=500, value=0)

# 5. 예매 요청 버튼 클릭 시 로직 실행
if st.button("예매 요청", type="primary"):
    # 입력받은 번호가 정상 범위(1~3)인지 확인
    if 1 <= choice <= 3:
        selected_price = prices[choice - 1] # 선택한 전시의 실제 가격
        
        # 소지한 돈과 가격 비교 조건문
        if money >= selected_price:
            st.success("🎉 예매 성공! 즐거운 관람 되세요.")
            st.balloons() # 화면에 풍선이 날아다니는 시각 효과
            
            # 잔돈 계산 및 포맷팅(, 추가) 출력
            change = money - selected_price
            st.info(f"💵 잔돈은 **{change:,}원**입니다.")
        else:
            # 잔액이 부족한 경우 안내 처리
            st.error(f"❌ 잔액이 부족합니다. (선택하신 전시는 {selected_price:,}원이며, 현재 {selected_price - money:,}원이 부족합니다.)")
    else:
        st.warning("⚠️ 올바른 전시 번호를 선택해 주세요.")
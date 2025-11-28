import uuid

import streamlit as st


st.set_page_config(
    page_title="스마트 레시피 & 식재료 도우미",
    page_icon="🍳",
    layout="wide",
)


def init_session_state():
    if "page" not in st.session_state:
        st.session_state.page = "home"
    if "selected_recipe" not in st.session_state:
        st.session_state.selected_recipe = None
    if "todos" not in st.session_state:
        st.session_state.todos = []


init_session_state()


RECIPES = [
    {
        "name": "토마토 바질 파스타",
        "description": "상큼한 토마토와 바질 향이 살아있는 클래식 파스타.",
        "tags": {"파스타", "채식", "토마토", "면", "간편식"},
        "ingredients": [
            {
                "name": "스파게티 면",
                "quantity_common": "2인분",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8A%A4%ED%8C%8C%EA%B2%8C%ED%8B%B0%20%EB%A9%B4",
            },
            {
                "name": "방울토마토",
                "quantity_common": "2컵",
                "quantity_metric": "300 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B0%A9%EC%9A%B8%ED%86%A0%EB%A7%88%ED%86%A0",
            },
            {
                "name": "신선한 바질",
                "quantity_common": "한 줌",
                "quantity_metric": "20 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B0%94%EC%A7%88%EC%9E%A5",
            },
            {
                "name": "올리브 오일",
                "quantity_common": "3큰술",
                "quantity_metric": "45 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%98%AC%EB%A6%AC%EB%B8%8C%EC%98%A4%EC%9D%BC",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1큰술",
                "quantity_metric": "15 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
            {
                "name": "후추",
                "quantity_common": "약간",
                "quantity_metric": "2 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B0%84%EB%A7%88%20%ED%9B%84%EC%B6%94",
            },
        ],
        "tools": [
            {
                "name": "파스타 냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%8C%8C%EC%8A%A4%ED%83%80%20%EB%83%84%EB%B9%84",
            },
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "면 집게",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%A9%B4%20%EC%A7%91%EA%B2%8C",
            },
        ],
        "steps": [
            "넉넉한 소금물에 스파게티 면을 포장지 지시에 따라 삶습니다.",
            "프라이팬에 올리브 오일을 두르고 다진 마늘을 약한 불에서 향을 내며 볶습니다.",
            "반으로 썬 방울토마토를 넣고 중간 불에서 3분간 볶습니다.",
            "삶은 면과 면수를 조금 넣고 섞은 뒤, 바질과 후추를 넣어 마무리합니다.",
        ],
    },
    {
        "name": "고추장 삼겹살 구이",
        "description": "매콤달콤한 고추장 양념이 잘 배어든 삼겹살 구이.",
        "tags": {"한식", "고기", "매콤", "밥반찬", "캠핑"},
        "ingredients": [
            {
                "name": "삼겹살",
                "quantity_common": "600 g",
                "quantity_metric": "600 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%82%BC%EA%B2%B9%EC%82%B4",
            },
            {
                "name": "고추장",
                "quantity_common": "3큰술",
                "quantity_metric": "60 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%A0%EC%B6%94%EC%9E%A5",
            },
            {
                "name": "간장",
                "quantity_common": "2큰술",
                "quantity_metric": "30 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B0%84%EC%9E%A5",
            },
            {
                "name": "설탕",
                "quantity_common": "1큰술",
                "quantity_metric": "12 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%84%A4%ED%83%95",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1큰술",
                "quantity_metric": "15 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
            {
                "name": "참기름",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%B0%B8%EA%B8%B0%EB%A6%84",
            },
        ],
        "tools": [
            {
                "name": "그릴 팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B7%B8%EB%A6%B4%20%ED%8C%AC",
            },
            {
                "name": "실리콘 솔",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8B%A4%EB%A6%AC%EC%BD%98%20%EC%86%94",
            },
            {
                "name": "집게",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A7%91%EA%B2%8C",
            },
        ],
        "steps": [
            "고추장, 간장, 설탕, 다진 마늘, 참기름을 섞어 양념장을 만듭니다.",
            "삼겹살에 양념장을 골고루 버무려 20분 이상 재워둡니다.",
            "예열한 그릴 팬에 삼겹살을 앞뒤로 노릇하게 구워줍니다.",
            "먹기 좋은 크기로 자른 뒤, 상추나 깻잎과 함께 곁들입니다.",
        ],
    },
    {
        "name": "두부 스테이크",
        "description": "담백한 두부에 채소를 곁들인 건강한 스테이크.",
        "tags": {"채식", "저칼로리", "건강식", "빠른요리"},
        "ingredients": [
            {
                "name": "단단한 두부",
                "quantity_common": "2모",
                "quantity_metric": "600 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%91%90%EB%B6%80",
            },
            {
                "name": "간장",
                "quantity_common": "2큰술",
                "quantity_metric": "30 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B0%84%EC%9E%A5",
            },
            {
                "name": "메이플 시럽",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%A9%94%EC%9D%B4%ED%94%8C%EC%8B%9C%EB%9F%BD",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1작은술",
                "quantity_metric": "5 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
            {
                "name": "올리브 오일",
                "quantity_common": "2큰술",
                "quantity_metric": "30 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%98%AC%EB%A6%AC%EB%B8%8C%EC%98%A4%EC%9D%BC",
            },
            {
                "name": "다진 파슬리",
                "quantity_common": "1큰술",
                "quantity_metric": "4 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%A7%88%EB%A5%B4%EC%B9%B4%ED%8C%8C%EC%8A%AC%EB%A6%AC",
            },
        ],
        "tools": [
            {
                "name": "코팅 팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%85%B8%EB%B0%94%20%ED%8C%AC",
            },
            {
                "name": "실리콘 주걱",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8B%A4%EB%A6%AC%EC%BD%98%20%EC%A3%BC%EA%B1%B1",
            },
            {
                "name": "키친타월",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%82%A4%EC%B9%9C%ED%83%80%EC%9B%94",
            },
        ],
        "steps": [
            "두부는 키친타월로 물기를 빼고 2cm 두께로 썹니다.",
            "간장, 메이플 시럽, 다진 마늘을 섞어 양념을 만듭니다.",
            "달군 팬에 올리브 오일을 두르고 두부를 앞뒤로 노릇하게 구워줍니다.",
            "양념을 둘러 고르게 졸인 뒤 파슬리를 뿌려 완성합니다.",
        ],
    },
    {
        "name": "김치볶음밥",
        "description": "신선한 김치와 고소한 참기름이 어우러진 한국식 볶음밥.",
        "tags": {"한식", "밥", "간편식", "빠른요리", "김치"},
        "ingredients": [
            {
                "name": "밥",
                "quantity_common": "2공기",
                "quantity_metric": "400 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B0%A5",
            },
            {
                "name": "김치",
                "quantity_common": "1컵",
                "quantity_metric": "150 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B9%80%EC%B9%98",
            },
            {
                "name": "계란",
                "quantity_common": "2개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%84%EB%9E%80",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
            {
                "name": "참기름",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%B0%B8%EA%B8%B0%EB%A6%84",
            },
            {
                "name": "식용유",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8B%9D%EC%9A%A9%EC%9C%A0",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "주걱",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A3%BC%EA%B1%B1",
            },
        ],
        "steps": [
            "김치는 물기를 짜고 적당한 크기로 썹니다.",
            "프라이팬에 식용유를 두르고 계란을 스크램블하여 먼저 볶아 덜어둡니다.",
            "같은 팬에 김치를 넣고 볶다가 밥을 넣어 고르게 펴줍니다.",
            "스크램블 계란과 대파를 넣고 볶은 뒤 참기름을 넣어 마무리합니다.",
        ],
    },
    {
        "name": "닭가슴살 샐러드",
        "description": "고단백 닭가슴살과 신선한 채소로 만든 건강한 샐러드.",
        "tags": {"건강식", "저칼로리", "단백질", "샐러드", "다이어트"},
        "ingredients": [
            {
                "name": "닭가슴살",
                "quantity_common": "200 g",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%AD%EA%B0%80%EC%8A%B4%EC%82%B4",
            },
            {
                "name": "양상추",
                "quantity_common": "2컵",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%EC%83%81%EC%B6%94",
            },
            {
                "name": "토마토",
                "quantity_common": "1개",
                "quantity_metric": "150 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%86%A0%EB%A7%88%ED%86%A0",
            },
            {
                "name": "오이",
                "quantity_common": "1/2개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%98%A4%EC%9D%B4",
            },
            {
                "name": "올리브 오일",
                "quantity_common": "2큰술",
                "quantity_metric": "30 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%98%AC%EB%A6%AC%EB%B8%8C%EC%98%A4%EC%9D%BC",
            },
            {
                "name": "레몬즙",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%A0%88%EB%AA%AC%EC%A6%99",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "샐러드 볼",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%83%90%EB%9F%AC%EB%93%9C%20%EB%B3%BC",
            },
        ],
        "steps": [
            "닭가슴살은 소금과 후추로 간을 한 뒤 프라이팬에서 앞뒤로 구워줍니다.",
            "양상추는 깨끗이 씻어 물기를 제거하고 한 입 크기로 찢습니다.",
            "토마토와 오이는 적당한 크기로 썹니다.",
            "샐러드 볼에 채소를 담고 구운 닭가슴살을 올린 뒤, 올리브 오일과 레몬즙 드레싱을 뿌립니다.",
        ],
    },
    {
        "name": "된장찌개",
        "description": "구수한 된장과 두부, 호박이 들어간 따뜻한 국물 요리.",
        "tags": {"한식", "국물", "밥반찬", "두부", "된장"},
        "ingredients": [
            {
                "name": "된장",
                "quantity_common": "2큰술",
                "quantity_metric": "40 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%90%9C%EC%9E%A5",
            },
            {
                "name": "두부",
                "quantity_common": "1/2모",
                "quantity_metric": "150 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%91%90%EB%B6%80",
            },
            {
                "name": "애호박",
                "quantity_common": "1/4개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%95%A0%ED%98%B8%EB%B0%95",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
            {
                "name": "양파",
                "quantity_common": "1/2개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%ED%8C%8C",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1작은술",
                "quantity_metric": "5 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
            {
                "name": "국자",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B5%AD%EC%9E%90",
            },
        ],
        "steps": [
            "냄비에 물 2컵을 넣고 된장을 풀어 끓입니다.",
            "양파와 애호박을 넣고 5분간 끓입니다.",
            "두부를 넣고 한 번 더 끓인 뒤 다진 마늘을 넣습니다.",
            "대파를 넣고 마지막으로 한 번 끓여 완성합니다.",
        ],
    },
    {
        "name": "계란말이",
        "description": "부드럽고 고소한 달걀로 만든 한국식 계란말이.",
        "tags": {"한식", "간편식", "빠른요리", "밥반찬", "계란"},
        "ingredients": [
            {
                "name": "계란",
                "quantity_common": "4개",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%84%EB%9E%80",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
            {
                "name": "소금",
                "quantity_common": "약간",
                "quantity_metric": "2 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EA%B8%88",
            },
            {
                "name": "식용유",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8B%9D%EC%9A%A9%EC%9C%A0",
            },
        ],
        "tools": [
            {
                "name": "계란말이 팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%84%EB%9E%80%EB%A7%90%EC%9D%B4%20%ED%8C%AC",
            },
            {
                "name": "젓가락",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A0%93%EA%B0%80%EB%9D%BD",
            },
        ],
        "steps": [
            "계란을 깨서 대파와 소금을 넣고 잘 풀어줍니다.",
            "팬에 식용유를 두르고 약한 불에서 예열합니다.",
            "계란물의 1/3을 부어 익히면서 말아줍니다.",
            "남은 계란물을 조금씩 부어가며 여러 번 말아 완성합니다.",
        ],
    },
    {
        "name": "마파두부",
        "description": "중국식 매콤한 두부 요리로 밥과 함께 먹기 좋은 반찬.",
        "tags": {"중식", "매콤", "밥반찬", "두부", "빠른요리"},
        "ingredients": [
            {
                "name": "부드러운 두부",
                "quantity_common": "1모",
                "quantity_metric": "300 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%91%90%EB%B6%80",
            },
            {
                "name": "돼지고기 다짐육",
                "quantity_common": "100 g",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8F%BC%EC%A7%80%EA%B3%A0%EA%B8%B0%20%EB%8B%A4%EC%A7%90%EC%9C%A1",
            },
            {
                "name": "고추장",
                "quantity_common": "1큰술",
                "quantity_metric": "20 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%A0%EC%B6%94%EC%9E%A5",
            },
            {
                "name": "간장",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B0%84%EC%9E%A5",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1큰술",
                "quantity_metric": "15 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "주걱",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A3%BC%EA%B1%B1",
            },
        ],
        "steps": [
            "두부는 깨지지 않게 주사위 모양으로 썹니다.",
            "프라이팬에 다짐육을 볶다가 다진 마늘과 대파를 넣어 볶습니다.",
            "고추장과 간장을 넣고 볶은 뒤 물을 조금 넣어 끓입니다.",
            "두부를 넣고 살짝 저어가며 양념이 배도록 끓여 완성합니다.",
        ],
    },
    {
        "name": "불고기",
        "description": "달콤한 양념에 재운 부드러운 소고기 구이.",
        "tags": {"한식", "고기", "밥반찬", "캠핑", "소고기"},
        "ingredients": [
            {
                "name": "소고기 불고기용",
                "quantity_common": "300 g",
                "quantity_metric": "300 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EA%B3%A0%EA%B8%B0%20%EB%B6%88%EA%B3%A0%EA%B8%B0",
            },
            {
                "name": "양파",
                "quantity_common": "1개",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%ED%8C%8C",
            },
            {
                "name": "대파",
                "quantity_common": "2대",
                "quantity_metric": "60 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%ED%8C%8C",
            },
            {
                "name": "간장",
                "quantity_common": "3큰술",
                "quantity_metric": "45 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B0%84%EC%9E%A5",
            },
            {
                "name": "설탕",
                "quantity_common": "2큰술",
                "quantity_metric": "24 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%84%A4%ED%83%95",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1큰술",
                "quantity_metric": "15 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
            {
                "name": "참기름",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%B0%B8%EA%B8%B0%EB%A6%84",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "집게",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A7%91%EA%B2%8C",
            },
        ],
        "steps": [
            "간장, 설탕, 다진 마늘, 참기름을 섞어 양념장을 만듭니다.",
            "소고기에 양념장을 넣고 양파와 대파를 함께 버무려 30분 이상 재웁니다.",
            "프라이팬에 기름을 두르고 고기를 볶습니다.",
            "고기가 익으면 채소를 넣고 함께 볶아 완성합니다.",
        ],
    },
    {
        "name": "치킨마요덮밥",
        "description": "부드러운 닭가슴살과 달콤한 마요네즈가 어우러진 덮밥.",
        "tags": {"일식", "밥", "간편식", "닭고기", "빠른요리"},
        "ingredients": [
            {
                "name": "닭가슴살",
                "quantity_common": "200 g",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%AD%EA%B0%80%EC%8A%B4%EC%82%B4",
            },
            {
                "name": "밥",
                "quantity_common": "2공기",
                "quantity_metric": "400 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B0%A5",
            },
            {
                "name": "양파",
                "quantity_common": "1/2개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%ED%8C%8C",
            },
            {
                "name": "마요네즈",
                "quantity_common": "3큰술",
                "quantity_metric": "45 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%A7%88%EC%9A%94%EB%84%A4%EC%A6%88",
            },
            {
                "name": "간장",
                "quantity_common": "2큰술",
                "quantity_metric": "30 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B0%84%EC%9E%A5",
            },
            {
                "name": "설탕",
                "quantity_common": "1큰술",
                "quantity_metric": "12 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%84%A4%ED%83%95",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "주걱",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A3%BC%EA%B1%B1",
            },
        ],
        "steps": [
            "닭가슴살은 한 입 크기로 썹니다.",
            "프라이팬에 닭가슴살을 볶다가 양파를 넣어 볶습니다.",
            "간장과 설탕을 넣고 양념이 배도록 볶습니다.",
            "밥 위에 고기를 올리고 마요네즈를 뿌려 완성합니다.",
        ],
    },
    {
        "name": "된장국수",
        "description": "구수한 된장 국물에 면을 넣은 시원한 국수 요리.",
        "tags": {"한식", "면", "국물", "간편식", "된장"},
        "ingredients": [
            {
                "name": "소면",
                "quantity_common": "2인분",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EB%A9%B4",
            },
            {
                "name": "된장",
                "quantity_common": "2큰술",
                "quantity_metric": "40 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%90%9C%EC%9E%A5",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
            {
                "name": "계란",
                "quantity_common": "1개",
                "quantity_metric": "50 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%84%EB%9E%80",
            },
            {
                "name": "김",
                "quantity_common": "1장",
                "quantity_metric": "2 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B9%80",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
            {
                "name": "면 집게",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%A9%B4%20%EC%A7%91%EA%B2%8C",
            },
        ],
        "steps": [
            "냄비에 물을 넣고 된장을 풀어 끓입니다.",
            "소면을 넣고 포장지 지시에 따라 삶습니다.",
            "계란을 풀어 넣고 대파를 넣어 마무리합니다.",
            "그릇에 담고 김을 올려 완성합니다.",
        ],
    },
    {
        "name": "닭볶음탕",
        "description": "매콤달콤한 양념에 닭고기와 채소를 넣어 끓인 요리.",
        "tags": {"한식", "닭고기", "매콤", "밥반찬", "국물"},
        "ingredients": [
            {
                "name": "닭봉",
                "quantity_common": "500 g",
                "quantity_metric": "500 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%AD%EB%B4%89",
            },
            {
                "name": "감자",
                "quantity_common": "2개",
                "quantity_metric": "300 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B0%90%EC%9E%90",
            },
            {
                "name": "당근",
                "quantity_common": "1개",
                "quantity_metric": "150 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%B9%EA%B7%BC",
            },
            {
                "name": "양파",
                "quantity_common": "1개",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%ED%8C%8C",
            },
            {
                "name": "고추장",
                "quantity_common": "3큰술",
                "quantity_metric": "60 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%A0%EC%B6%94%EC%9E%A5",
            },
            {
                "name": "고춧가루",
                "quantity_common": "1큰술",
                "quantity_metric": "10 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%A0%EC%B6%A7%EA%B0%80%EB%A3%A8",
            },
            {
                "name": "간장",
                "quantity_common": "2큰술",
                "quantity_metric": "30 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B0%84%EC%9E%A5",
            },
            {
                "name": "설탕",
                "quantity_common": "1큰술",
                "quantity_metric": "12 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%84%A4%ED%83%95",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
            {
                "name": "국자",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B5%AD%EC%9E%90",
            },
        ],
        "steps": [
            "닭봉은 깨끗이 씻어 준비합니다.",
            "고추장, 고춧가루, 간장, 설탕을 섞어 양념장을 만듭니다.",
            "냄비에 닭봉과 양념장을 넣고 끓입니다.",
            "감자, 당근, 양파를 넣고 채소가 익을 때까지 끓여 완성합니다.",
        ],
    },
    {
        "name": "새우볶음밥",
        "description": "고소한 새우와 계란을 넣은 볶음밥.",
        "tags": {"중식", "밥", "해산물", "간편식", "빠른요리"},
        "ingredients": [
            {
                "name": "밥",
                "quantity_common": "2공기",
                "quantity_metric": "400 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B0%A5",
            },
            {
                "name": "새우",
                "quantity_common": "150 g",
                "quantity_metric": "150 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%83%88%EC%9A%B0",
            },
            {
                "name": "계란",
                "quantity_common": "2개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%84%EB%9E%80",
            },
            {
                "name": "양파",
                "quantity_common": "1/2개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%ED%8C%8C",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
            {
                "name": "식용유",
                "quantity_common": "2큰술",
                "quantity_metric": "30 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8B%9D%EC%9A%A9%EC%9C%A0",
            },
            {
                "name": "소금",
                "quantity_common": "약간",
                "quantity_metric": "2 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EA%B8%88",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "주걱",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A3%BC%EA%B1%B1",
            },
        ],
        "steps": [
            "새우는 껍질을 벗기고 등쪽에 칼집을 넣어 준비합니다.",
            "프라이팬에 계란을 스크램블하여 덜어둡니다.",
            "같은 팬에 새우를 볶다가 양파와 대파를 넣어 볶습니다.",
            "밥을 넣고 계란과 함께 볶은 뒤 소금으로 간을 맞춥니다.",
        ],
    },
    {
        "name": "오므라이스",
        "description": "부드러운 계란으로 밥을 감싼 일식 덮밥.",
        "tags": {"일식", "밥", "계란", "간편식", "빠른요리"},
        "ingredients": [
            {
                "name": "밥",
                "quantity_common": "2공기",
                "quantity_metric": "400 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B0%A5",
            },
            {
                "name": "계란",
                "quantity_common": "3개",
                "quantity_metric": "150 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%84%EB%9E%80",
            },
            {
                "name": "양파",
                "quantity_common": "1/2개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%ED%8C%8C",
            },
            {
                "name": "햄",
                "quantity_common": "50 g",
                "quantity_metric": "50 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%96%84",
            },
            {
                "name": "케첩",
                "quantity_common": "2큰술",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%BC%80%EC%B2%A9",
            },
            {
                "name": "식용유",
                "quantity_common": "2큰술",
                "quantity_metric": "30 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8B%9D%EC%9A%A9%EC%9C%A0",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "주걱",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A3%BC%EA%B1%B1",
            },
        ],
        "steps": [
            "양파와 햄을 잘게 썹니다.",
            "프라이팬에 양파와 햄을 볶다가 밥을 넣고 케첩을 넣어 볶음밥을 만듭니다.",
            "볶음밥을 그릇에 담아 모양을 만듭니다.",
            "프라이팬에 계란을 풀어 부드럽게 익혀 볶음밥 위에 올려 완성합니다.",
        ],
    },
    {
        "name": "잡채",
        "description": "다양한 채소와 고명이 어우러진 한국식 면 요리.",
        "tags": {"한식", "면", "밥반찬", "채소", "간편식"},
        "ingredients": [
            {
                "name": "당면",
                "quantity_common": "100 g",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%B9%EB%A9%B4",
            },
            {
                "name": "시금치",
                "quantity_common": "100 g",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8B%9C%EA%B8%88%EC%B9%98",
            },
            {
                "name": "당근",
                "quantity_common": "1/2개",
                "quantity_metric": "75 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%B9%EA%B7%BC",
            },
            {
                "name": "버섯",
                "quantity_common": "50 g",
                "quantity_metric": "50 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B2%84%EC%84%AF",
            },
            {
                "name": "간장",
                "quantity_common": "2큰술",
                "quantity_metric": "30 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B0%84%EC%9E%A5",
            },
            {
                "name": "설탕",
                "quantity_common": "1큰술",
                "quantity_metric": "12 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%84%A4%ED%83%95",
            },
            {
                "name": "참기름",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%B0%B8%EA%B8%B0%EB%A6%84",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
        ],
        "steps": [
            "당면은 물에 불려 삶아 준비합니다.",
            "시금치는 데쳐서 물기를 짜고, 당근과 버섯은 채썹니다.",
            "채소들을 각각 볶아 준비합니다.",
            "당면에 간장, 설탕, 참기름을 넣고 볶다가 채소를 넣어 섞어 완성합니다.",
        ],
    },
    {
        "name": "된장찜닭",
        "description": "된장 양념에 닭고기와 채소를 넣어 찐 요리.",
        "tags": {"한식", "닭고기", "밥반찬", "된장", "찜"},
        "ingredients": [
            {
                "name": "닭다리",
                "quantity_common": "500 g",
                "quantity_metric": "500 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%AD%EB%8B%A4%EB%A6%AC",
            },
            {
                "name": "감자",
                "quantity_common": "2개",
                "quantity_metric": "300 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B0%90%EC%9E%90",
            },
            {
                "name": "양파",
                "quantity_common": "1개",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%ED%8C%8C",
            },
            {
                "name": "된장",
                "quantity_common": "2큰술",
                "quantity_metric": "40 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%90%9C%EC%9E%A5",
            },
            {
                "name": "고추장",
                "quantity_common": "1큰술",
                "quantity_metric": "20 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%A0%EC%B6%94%EC%9E%A5",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1큰술",
                "quantity_metric": "15 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
            {
                "name": "국자",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B5%AD%EC%9E%90",
            },
        ],
        "steps": [
            "된장과 고추장, 다진 마늘을 섞어 양념장을 만듭니다.",
            "냄비에 닭다리와 양념장을 넣고 끓입니다.",
            "감자와 양파를 넣고 닭이 익을 때까지 끓입니다.",
            "국물이 적당히 졸아들면 완성합니다.",
        ],
    },
    {
        "name": "스테이크",
        "description": "부드러운 소고기 스테이크에 소스를 곁들인 요리.",
        "tags": {"양식", "고기", "소고기", "특식", "스테이크"},
        "ingredients": [
            {
                "name": "소고기 스테이크용",
                "quantity_common": "200 g",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EA%B3%A0%EA%B8%B0%20%EC%8A%A4%ED%85%8C%EC%9D%B4%ED%81%AC",
            },
            {
                "name": "버터",
                "quantity_common": "20 g",
                "quantity_metric": "20 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B2%84%ED%84%B0",
            },
            {
                "name": "소금",
                "quantity_common": "약간",
                "quantity_metric": "2 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EA%B8%88",
            },
            {
                "name": "후추",
                "quantity_common": "약간",
                "quantity_metric": "2 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B0%84%EB%A7%88%20%ED%9B%84%EC%B6%94",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "집게",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A7%91%EA%B2%8C",
            },
        ],
        "steps": [
            "소고기는 실온에 두어 온도를 맞춥니다.",
            "소금과 후추로 양면에 간을 합니다.",
            "프라이팬을 강불로 달구고 고기를 넣어 구워줍니다.",
            "버터를 넣고 고기를 뒤집어 원하는 익힘 정도까지 구워 완성합니다.",
        ],
    },
    {
        "name": "크림파스타",
        "description": "부드러운 크림 소스에 파스타를 넣은 양식.",
        "tags": {"양식", "파스타", "면", "크림", "간편식"},
        "ingredients": [
            {
                "name": "파스타 면",
                "quantity_common": "2인분",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%8C%8C%EC%8A%A4%ED%83%80%20%EB%A9%B4",
            },
            {
                "name": "베이컨",
                "quantity_common": "100 g",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B2%A0%EC%9D%B4%EC%BB%AC",
            },
            {
                "name": "양파",
                "quantity_common": "1/2개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%ED%8C%8C",
            },
            {
                "name": "생크림",
                "quantity_common": "200 ml",
                "quantity_metric": "200 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%83%9D%ED%81%AC%EB%A6%BC",
            },
            {
                "name": "버터",
                "quantity_common": "20 g",
                "quantity_metric": "20 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B2%84%ED%84%B0",
            },
            {
                "name": "파마산 치즈",
                "quantity_common": "2큰술",
                "quantity_metric": "20 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%8C%8C%EB%A7%88%EC%82%B0%20%EC%B9%98%EC%A6%88",
            },
        ],
        "tools": [
            {
                "name": "파스타 냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%8C%8C%EC%8A%A4%ED%83%80%20%EB%83%84%EB%B9%84",
            },
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
        ],
        "steps": [
            "파스타 면을 소금물에 삶아 준비합니다.",
            "프라이팬에 베이컨을 볶다가 양파를 넣어 볶습니다.",
            "생크림을 넣고 끓이다가 삶은 파스타를 넣어 섞습니다.",
            "버터와 파마산 치즈를 넣어 마무리합니다.",
        ],
    },
    {
        "name": "떡볶이",
        "description": "매콤달콤한 양념에 떡을 넣어 볶은 한국식 간식.",
        "tags": {"한식", "간식", "매콤", "떡", "빠른요리"},
        "ingredients": [
            {
                "name": "떡볶이 떡",
                "quantity_common": "300 g",
                "quantity_metric": "300 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%96%A1%EB%B3%B6%EC%9D%B4%20%EB%96%A1",
            },
            {
                "name": "어묵",
                "quantity_common": "100 g",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%B4%EB%AC%B5",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
            {
                "name": "고추장",
                "quantity_common": "2큰술",
                "quantity_metric": "40 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%A0%EC%B6%94%EC%9E%A5",
            },
            {
                "name": "설탕",
                "quantity_common": "1큰술",
                "quantity_metric": "12 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%84%A4%ED%83%95",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1작은술",
                "quantity_metric": "5 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
            {
                "name": "주걱",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A3%BC%EA%B1%B1",
            },
        ],
        "steps": [
            "냄비에 물을 넣고 고추장, 설탕, 다진 마늘을 넣어 끓입니다.",
            "떡을 넣고 끓이다가 어묵을 넣습니다.",
            "대파를 넣고 국물이 적당히 졸아들 때까지 끓입니다.",
            "떡이 부드러워지면 완성합니다.",
        ],
    },
    {
        "name": "연어샐러드",
        "description": "신선한 연어와 채소로 만든 건강한 샐러드.",
        "tags": {"양식", "해산물", "샐러드", "건강식", "연어"},
        "ingredients": [
            {
                "name": "연어",
                "quantity_common": "150 g",
                "quantity_metric": "150 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%97%B0%EC%96%B4",
            },
            {
                "name": "양상추",
                "quantity_common": "2컵",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%EC%83%81%EC%B6%94",
            },
            {
                "name": "토마토",
                "quantity_common": "1개",
                "quantity_metric": "150 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%86%A0%EB%A7%88%ED%86%A0",
            },
            {
                "name": "올리브 오일",
                "quantity_common": "2큰술",
                "quantity_metric": "30 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%98%AC%EB%A6%AC%EB%B8%8C%EC%98%A4%EC%9D%BC",
            },
            {
                "name": "레몬즙",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%A0%88%EB%AA%AC%EC%A6%99",
            },
            {
                "name": "소금",
                "quantity_common": "약간",
                "quantity_metric": "2 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EA%B8%88",
            },
        ],
        "tools": [
            {
                "name": "샐러드 볼",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%83%90%EB%9F%AC%EB%93%9C%20%EB%B3%BC",
            },
            {
                "name": "도마",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8F%84%EB%A7%88",
            },
        ],
        "steps": [
            "연어는 얇게 썰어 준비합니다.",
            "양상추는 깨끗이 씻어 물기를 제거하고 한 입 크기로 찢습니다.",
            "토마토는 적당한 크기로 썹니다.",
            "샐러드 볼에 채소를 담고 연어를 올린 뒤, 올리브 오일과 레몬즙 드레싱을 뿌립니다.",
        ],
    },
    {
        "name": "김치전",
        "description": "신선한 김치를 넣어 구운 한국식 전.",
        "tags": {"한식", "전", "김치", "간식", "빠른요리"},
        "ingredients": [
            {
                "name": "김치",
                "quantity_common": "1컵",
                "quantity_metric": "150 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B9%80%EC%B9%98",
            },
            {
                "name": "밀가루",
                "quantity_common": "1컵",
                "quantity_metric": "120 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B0%80%EA%B0%80%EB%A3%A8",
            },
            {
                "name": "계란",
                "quantity_common": "1개",
                "quantity_metric": "50 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%84%EB%9E%80",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
            {
                "name": "식용유",
                "quantity_common": "3큰술",
                "quantity_metric": "45 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8B%9D%EC%9A%A9%EC%9C%A0",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "주걱",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A3%BC%EA%B1%B1",
            },
        ],
        "steps": [
            "김치는 물기를 짜고 적당한 크기로 썹니다.",
            "밀가루에 계란과 물을 넣어 반죽을 만듭니다.",
            "반죽에 김치와 대파를 넣고 섞습니다.",
            "프라이팬에 기름을 두르고 반죽을 부어 앞뒤로 노릇하게 구워줍니다.",
        ],
    },
    {
        "name": "된장국",
        "description": "구수한 된장으로 끓인 시원한 국물 요리.",
        "tags": {"한식", "국물", "밥반찬", "된장", "간편식"},
        "ingredients": [
            {
                "name": "된장",
                "quantity_common": "2큰술",
                "quantity_metric": "40 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%90%9C%EC%9E%A5",
            },
            {
                "name": "두부",
                "quantity_common": "1/4모",
                "quantity_metric": "75 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%91%90%EB%B6%80",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1작은술",
                "quantity_metric": "5 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
            {
                "name": "국자",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B5%AD%EC%9E%90",
            },
        ],
        "steps": [
            "냄비에 물을 넣고 된장을 풀어 끓입니다.",
            "두부를 넣고 한 번 더 끓입니다.",
            "다진 마늘을 넣고 끓이다가 대파를 넣어 마무리합니다.",
            "한 번 더 끓여 완성합니다.",
        ],
    },
    {
        "name": "볶음밥",
        "description": "간단하고 맛있는 기본 볶음밥.",
        "tags": {"중식", "밥", "간편식", "빠른요리", "기본"},
        "ingredients": [
            {
                "name": "밥",
                "quantity_common": "2공기",
                "quantity_metric": "400 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B0%A5",
            },
            {
                "name": "계란",
                "quantity_common": "2개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%84%EB%9E%80",
            },
            {
                "name": "양파",
                "quantity_common": "1/2개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%96%91%ED%8C%8C",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
            {
                "name": "식용유",
                "quantity_common": "2큰술",
                "quantity_metric": "30 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8B%9D%EC%9A%A9%EC%9C%A0",
            },
            {
                "name": "소금",
                "quantity_common": "약간",
                "quantity_metric": "2 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EA%B8%88",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "주걱",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A3%BC%EA%B1%B1",
            },
        ],
        "steps": [
            "프라이팬에 계란을 스크램블하여 덜어둡니다.",
            "같은 팬에 양파와 대파를 볶습니다.",
            "밥을 넣고 고르게 펴가며 볶습니다.",
            "스크램블 계란을 넣고 소금으로 간을 맞춰 완성합니다.",
        ],
    },
    {
        "name": "닭강정",
        "description": "바삭하게 튀긴 닭고기에 매콤달콤한 양념을 입힌 요리.",
        "tags": {"한식", "닭고기", "튀김", "간식", "매콤"},
        "ingredients": [
            {
                "name": "닭봉",
                "quantity_common": "500 g",
                "quantity_metric": "500 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%AD%EB%B4%89",
            },
            {
                "name": "튀김가루",
                "quantity_common": "1컵",
                "quantity_metric": "120 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%8A%80%EA%B9%80%EA%B0%80%EB%A3%A8",
            },
            {
                "name": "고추장",
                "quantity_common": "2큰술",
                "quantity_metric": "40 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%A0%EC%B6%94%EC%9E%A5",
            },
            {
                "name": "케첩",
                "quantity_common": "2큰술",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%BC%80%EC%B2%A9",
            },
            {
                "name": "설탕",
                "quantity_common": "2큰술",
                "quantity_metric": "24 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%84%A4%ED%83%95",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1큰술",
                "quantity_metric": "15 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
            {
                "name": "식용유",
                "quantity_common": "적당량",
                "quantity_metric": "500 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8B%9D%EC%9A%A9%EC%9C%A0",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "집게",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%A7%91%EA%B2%8C",
            },
        ],
        "steps": [
            "닭봉은 한 입 크기로 자릅니다.",
            "튀김가루를 묻혀 기름에 튀깁니다.",
            "고추장, 케첩, 설탕, 다진 마늘을 섞어 양념장을 만듭니다.",
            "튀긴 닭고기에 양념장을 버무려 완성합니다.",
        ],
    },
    {
        "name": "미역국",
        "description": "영양이 풍부한 미역으로 끓인 시원한 국물 요리.",
        "tags": {"한식", "국물", "밥반찬", "미역", "건강식"},
        "ingredients": [
            {
                "name": "마른 미역",
                "quantity_common": "10 g",
                "quantity_metric": "10 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%AF%B8%EC%97%AD",
            },
            {
                "name": "소고기",
                "quantity_common": "50 g",
                "quantity_metric": "50 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EA%B3%A0%EA%B8%B0",
            },
            {
                "name": "참기름",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%B0%B8%EA%B8%B0%EB%A6%84",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1작은술",
                "quantity_metric": "5 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
            {
                "name": "국자",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B5%AD%EC%9E%90",
            },
        ],
        "steps": [
            "마른 미역은 물에 불려 준비합니다.",
            "냄비에 참기름을 두르고 소고기를 볶습니다.",
            "미역을 넣고 볶다가 물을 넣어 끓입니다.",
            "다진 마늘을 넣고 한 번 더 끓여 완성합니다.",
        ],
    },
    {
        "name": "치즈라면",
        "description": "라면에 치즈를 넣어 더욱 부드럽고 고소하게 만든 요리.",
        "tags": {"간식", "면", "간편식", "빠른요리", "라면"},
        "ingredients": [
            {
                "name": "라면",
                "quantity_common": "1봉",
                "quantity_metric": "120 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%9D%BC%EB%A9%B4",
            },
            {
                "name": "치즈",
                "quantity_common": "1장",
                "quantity_metric": "20 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%B9%98%EC%A6%88",
            },
            {
                "name": "계란",
                "quantity_common": "1개",
                "quantity_metric": "50 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%84%EB%9E%80",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
        ],
        "steps": [
            "냄비에 물을 넣고 라면을 끓입니다.",
            "라면이 익으면 계란을 넣습니다.",
            "치즈를 올리고 한 번 더 끓여 완성합니다.",
        ],
    },
    {
        "name": "콩나물국",
        "description": "시원하고 깔끔한 콩나물로 끓인 국물 요리.",
        "tags": {"한식", "국물", "밥반찬", "콩나물", "간편식"},
        "ingredients": [
            {
                "name": "콩나물",
                "quantity_common": "200 g",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%BD%A9%EB%82%98%EB%AC%BC",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1작은술",
                "quantity_metric": "5 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
            {
                "name": "소금",
                "quantity_common": "약간",
                "quantity_metric": "2 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EA%B8%88",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
            {
                "name": "국자",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B5%AD%EC%9E%90",
            },
        ],
        "steps": [
            "콩나물은 깨끗이 씻어 준비합니다.",
            "냄비에 물을 넣고 콩나물을 넣어 끓입니다.",
            "다진 마늘을 넣고 끓이다가 대파를 넣습니다.",
            "소금으로 간을 맞춰 완성합니다.",
        ],
    },
    {
        "name": "비빔밥",
        "description": "다양한 나물과 고추장을 넣어 비빈 한국식 밥 요리.",
        "tags": {"한식", "밥", "밥반찬", "나물", "건강식"},
        "ingredients": [
            {
                "name": "밥",
                "quantity_common": "2공기",
                "quantity_metric": "400 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B0%A5",
            },
            {
                "name": "시금치",
                "quantity_common": "100 g",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%8B%9C%EA%B8%88%EC%B9%98",
            },
            {
                "name": "콩나물",
                "quantity_common": "100 g",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%BD%A9%EB%82%98%EB%AC%BC",
            },
            {
                "name": "당근",
                "quantity_common": "1/2개",
                "quantity_metric": "75 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%B9%EA%B7%BC",
            },
            {
                "name": "고추장",
                "quantity_common": "2큰술",
                "quantity_metric": "40 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%A0%EC%B6%94%EC%9E%A5",
            },
            {
                "name": "참기름",
                "quantity_common": "1큰술",
                "quantity_metric": "15 ml",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%B0%B8%EA%B8%B0%EB%A6%84",
            },
        ],
        "tools": [
            {
                "name": "프라이팬",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%ED%94%84%EB%9D%BC%EC%9D%B4%ED%8C%AC",
            },
            {
                "name": "볼",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%B3%BC",
            },
        ],
        "steps": [
            "시금치는 데쳐서 물기를 짜고, 콩나물은 삶아 준비합니다.",
            "당근은 채썰어 볶아 준비합니다.",
            "밥 위에 나물들을 올리고 고추장과 참기름을 넣어 비빕니다.",
            "고르게 섞어 완성합니다.",
        ],
    },
    {
        "name": "계란탕",
        "description": "부드러운 계란으로 만든 시원한 국물 요리.",
        "tags": {"한식", "국물", "밥반찬", "계란", "간편식"},
        "ingredients": [
            {
                "name": "계란",
                "quantity_common": "2개",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%84%EB%9E%80",
            },
            {
                "name": "대파",
                "quantity_common": "1대",
                "quantity_metric": "30 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8C%80%ED%8C%8C",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1작은술",
                "quantity_metric": "5 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
            {
                "name": "소금",
                "quantity_common": "약간",
                "quantity_metric": "2 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EA%B8%88",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
            {
                "name": "국자",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B5%AD%EC%9E%90",
            },
        ],
        "steps": [
            "냄비에 물을 넣고 끓입니다.",
            "계란을 풀어 넣고 젓지 말고 익힙니다.",
            "다진 마늘을 넣고 끓이다가 대파를 넣습니다.",
            "소금으로 간을 맞춰 완성합니다.",
        ],
    },
    {
        "name": "떡국",
        "description": "새해에 먹는 흰 떡으로 만든 시원한 국물 요리.",
        "tags": {"한식", "국물", "떡", "밥반찬", "명절음식"},
        "ingredients": [
            {
                "name": "떡국 떡",
                "quantity_common": "200 g",
                "quantity_metric": "200 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%96%A1%EA%B5%AD%20%EB%96%A1",
            },
            {
                "name": "소고기",
                "quantity_common": "100 g",
                "quantity_metric": "100 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EC%86%8C%EA%B3%A0%EA%B8%B0",
            },
            {
                "name": "계란",
                "quantity_common": "1개",
                "quantity_metric": "50 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B3%84%EB%9E%80",
            },
            {
                "name": "김",
                "quantity_common": "1장",
                "quantity_metric": "2 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B9%80",
            },
            {
                "name": "다진 마늘",
                "quantity_common": "1작은술",
                "quantity_metric": "5 g",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%8B%A4%EC%A7%84%EB%A7%88%EB%8A%90",
            },
        ],
        "tools": [
            {
                "name": "냄비",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EB%83%84%EB%B9%84",
            },
            {
                "name": "국자",
                "purchase_url": "https://search.shopping.naver.com/search/all?query=%EA%B5%AD%EC%9E%90",
            },
        ],
        "steps": [
            "냄비에 물을 넣고 소고기를 넣어 끓입니다.",
            "떡을 넣고 끓이다가 다진 마늘을 넣습니다.",
            "계란을 풀어 넣고 한 번 더 끓입니다.",
            "그릇에 담고 김을 올려 완성합니다.",
        ],
    },
]


INGREDIENT_PREP_GUIDES = [
    {
        "name": "방울토마토",
        "aliases": {"토마토", "대추토마토"},
        "category": "채소",
        "prep": [
            "깨끗이 씻은 뒤 물기를 제거합니다.",
            "꼭지를 제거하고 반으로 잘라 사용하면 양념이 잘 배입니다.",
            "껍질을 벗기고 싶다면 끓는 물에 10초간 데친 후 얼음물에 담급니다.",
        ],
    },
    {
        "name": "삼겹살",
        "aliases": {"돼지고기 삼겹살"},
        "category": "육류",
        "prep": [
            "겉면의 핏물을 키친타월로 닦아줍니다.",
            "칼집을 넣으면 양념이 잘 배고 구울 때 말림을 방지합니다.",
            "냉동 상태라면 냉장고에서 천천히 해동한 뒤 사용합니다.",
        ],
    },
    {
        "name": "바질",
        "aliases": {"생바질", "스위트바질"},
        "category": "허브",
        "prep": [
            "줄기째 찬물에 씻은 뒤 물기를 제거합니다.",
            "잎만 떼어내어 바로 사용하며, 잎을 비틀지 말고 살짝 뜯습니다.",
            "남은 바질은 종이타월로 싸서 밀폐 용기에 보관하면 향이 오래 갑니다.",
        ],
    },
    {
        "name": "두부",
        "aliases": {"단단한 두부", "부침용 두부"},
        "category": "콩/가공식품",
        "prep": [
            "사용 전 15분 정도 압을 주어 물기를 최대한 제거합니다.",
            "칼로 균일하게 썬 후, 팬에 구울 때는 눌어붙지 않도록 기름을 약간 더합니다.",
            "조림용이라면 간이 잘 배도록 격자 모양으로 칼집을 내줍니다.",
        ],
    },
    {
        "name": "소고기",
        "aliases": {"소고기 불고기용", "소고기 스테이크용", "한우"},
        "category": "육류",
        "prep": [
            "불고기용은 얇게 썰어 사용하며, 스테이크용은 실온에 30분 정도 두어 온도를 맞춥니다.",
            "핏물을 키친타월로 닦아내고, 불고기용은 칼등으로 두드려 부드럽게 만듭니다.",
            "냉동 상태라면 냉장고에서 천천히 해동한 뒤 사용합니다.",
        ],
    },
    {
        "name": "닭가슴살",
        "aliases": {"닭가슴살", "닭고기 가슴살"},
        "category": "육류",
        "prep": [
            "껍질과 지방을 제거하고 깨끗이 씻어 물기를 제거합니다.",
            "두께가 두꺼우면 칼로 가로로 자르거나 칼등으로 두드려 두께를 맞춥니다.",
            "소금과 후추로 미리 간을 하면 더욱 맛있습니다.",
        ],
    },
    {
        "name": "닭봉",
        "aliases": {"닭봉", "닭다리봉", "닭고기 봉"},
        "category": "육류",
        "prep": [
            "깨끗이 씻어 핏물을 제거합니다.",
            "끝부분의 뼈를 제거하거나 한 입 크기로 자릅니다.",
            "칼집을 넣으면 양념이 잘 배고 익는 시간이 단축됩니다.",
        ],
    },
    {
        "name": "감자",
        "aliases": {"감자", "포테이토"},
        "category": "채소",
        "prep": [
            "껍질을 벗기고 깨끗이 씻은 뒤 물에 담가 변색을 방지합니다.",
            "사용 직전에 껍질을 벗기고, 크기에 따라 적당한 크기로 썹니다.",
            "끓는 물에 데치거나 찜기에 쪄서 사용할 수 있습니다.",
        ],
    },
    {
        "name": "당근",
        "aliases": {"당근", "캐롯"},
        "category": "채소",
        "prep": [
            "껍질을 벗기고 깨끗이 씻어 물기를 제거합니다.",
            "용도에 따라 채썰기, 납작썰기, 깍둑썰기 등으로 썹니다.",
            "볶음 요리에는 미리 데치면 색이 선명해집니다.",
        ],
    },
    {
        "name": "새우",
        "aliases": {"새우", "대하", "중하"},
        "category": "해산물",
        "prep": [
            "껍질과 머리를 제거하고 등쪽에 칼집을 넣어 내장을 제거합니다.",
            "소금물에 살짝 씻어 물기를 제거합니다.",
            "큰 새우는 등쪽에 칼집을 넣으면 모양이 예쁘고 양념이 잘 배입니다.",
        ],
    },
    {
        "name": "시금치",
        "aliases": {"시금치", "시금잎"},
        "category": "채소",
        "prep": [
            "뿌리 부분을 제거하고 찬물에 여러 번 씻어 모래를 제거합니다.",
            "끓는 물에 살짝 데친 뒤 찬물에 헹구어 물기를 꽉 짜줍니다.",
            "데칠 때 소금을 조금 넣으면 색이 선명해집니다.",
        ],
    },
    {
        "name": "버섯",
        "aliases": {"버섯", "팽이버섯", "느타리버섯", "새송이버섯"},
        "category": "채소",
        "prep": [
            "깨끗이 씻어 물기를 제거합니다.",
            "버섯 종류에 따라 줄기 부분을 제거하거나 적당한 크기로 자릅니다.",
            "물에 오래 담가두지 말고 사용 직전에 씻어야 합니다.",
        ],
    },
    {
        "name": "연어",
        "aliases": {"연어", "연어회", "생연어"},
        "category": "해산물",
        "prep": [
            "신선한 연어는 얇게 썰어 사용합니다.",
            "껍질을 제거하고 가시를 확인하여 제거합니다.",
            "냉장 보관하여 사용 직전에 꺼내어 썹니다.",
        ],
    },
    {
        "name": "콩나물",
        "aliases": {"콩나물", "숙주나물"},
        "category": "채소",
        "prep": [
            "깨끗이 씻어 껍질과 썩은 부분을 제거합니다.",
            "끓는 물에 살짝 데치거나 그대로 사용할 수 있습니다.",
            "데칠 때는 너무 오래 데치지 말아 아삭한 식감을 유지합니다.",
        ],
    },
    {
        "name": "미역",
        "aliases": {"마른 미역", "미역", "다시마"},
        "category": "해산물",
        "prep": [
            "마른 미역은 찬물에 불려 부드럽게 만듭니다.",
            "불린 미역은 깨끗이 씻어 모래를 제거합니다.",
            "너무 오래 불리지 말고 적당히 불려 사용합니다.",
        ],
    },
    {
        "name": "떡",
        "aliases": {"떡볶이 떡", "떡국 떡", "가래떡"},
        "category": "곡물/가공식품",
        "prep": [
            "떡볶이 떡은 물에 살짝 헹구어 사용합니다.",
            "떡국 떡은 적당한 크기로 썰어 사용합니다.",
            "딱딱해진 떡은 찬물에 잠시 담가 부드럽게 만듭니다.",
        ],
    },
    {
        "name": "어묵",
        "aliases": {"어묵", "오뎅", "어묵볼"},
        "category": "가공식품",
        "prep": [
            "적당한 크기로 썰어 사용합니다.",
            "끓는 물에 데치면 부드러워집니다.",
            "칼집을 넣으면 양념이 잘 배입니다.",
        ],
    },
    {
        "name": "당면",
        "aliases": {"당면", "고사리당면", "녹두당면"},
        "category": "면류",
        "prep": [
            "찬물에 30분 이상 불려 부드럽게 만듭니다.",
            "끓는 물에 삶아 투명해질 때까지 익힙니다.",
            "삶은 당면은 찬물에 헹구어 전분기를 제거합니다.",
        ],
    },
    {
        "name": "양파",
        "aliases": {"양파", "양파", "서양양파"},
        "category": "채소",
        "prep": [
            "껍질을 벗기고 깨끗이 씻어 물기를 제거합니다.",
            "용도에 따라 채썰기, 다지기, 링 모양으로 썹니다.",
            "매운맛을 줄이려면 찬물에 잠시 담가둡니다.",
        ],
    },
    {
        "name": "애호박",
        "aliases": {"애호박", "호박", "채소호박"},
        "category": "채소",
        "prep": [
            "껍질을 벗기고 깨끗이 씻어 물기를 제거합니다.",
            "씨를 제거하고 적당한 크기로 썹니다.",
            "너무 오래 끓이지 말아 식감을 유지합니다.",
        ],
    },
    {
        "name": "오이",
        "aliases": {"오이", "채소오이"},
        "category": "채소",
        "prep": [
            "깨끗이 씻어 물기를 제거합니다.",
            "껍질을 벗기거나 그대로 사용할 수 있습니다.",
            "샐러드용은 얇게 썰고, 볶음용은 두껍게 썹니다.",
        ],
    },
    {
        "name": "양상추",
        "aliases": {"양상추", "레터스", "상추"},
        "category": "채소",
        "prep": [
            "잎을 떼어내어 찬물에 깨끗이 씻습니다.",
            "물기를 완전히 제거하고 한 입 크기로 찢습니다.",
            "신선도를 유지하려면 사용 직전에 씻어야 합니다.",
        ],
    },
    {
        "name": "베이컨",
        "aliases": {"베이컨", "스모크베이컨"},
        "category": "육류/가공식품",
        "prep": [
            "적당한 크기로 자르거나 그대로 사용합니다.",
            "프라이팬에 볶을 때는 기름이 많이 나오므로 적은 기름으로 볶습니다.",
            "바삭하게 구우려면 중불에서 천천히 볶습니다.",
        ],
    },
    {
        "name": "햄",
        "aliases": {"햄", "스팸", "소시지"},
        "category": "육류/가공식품",
        "prep": [
            "적당한 크기로 썰어 사용합니다.",
            "볶음 요리에는 잘게 썰어 사용합니다.",
            "기름이 많으면 키친타월로 닦아 사용합니다.",
        ],
    },
]


def search_recipes(
    keyword: str,
    include_tags: set,
    exclude_tags: set,
    include_ingredients: set,
    exclude_ingredients: set,
):
    def match(recipe):
        target = " ".join(
            [recipe["name"], recipe["description"]] + [ing["name"] for ing in recipe["ingredients"]]
        ).lower()
        if keyword and keyword.lower() not in target:
            return False
        if include_tags and not include_tags.issubset(recipe["tags"]):
            return False
        if exclude_tags and recipe["tags"] & exclude_tags:
            return False
        recipe_ingredients = {ing["name"] for ing in recipe["ingredients"]}
        if include_ingredients and not include_ingredients.issubset(recipe_ingredients):
            return False
        if exclude_ingredients and recipe_ingredients & exclude_ingredients:
            return False
        return True

    return [recipe for recipe in RECIPES if match(recipe)]


def search_prep_guides(keyword: str, category: str | None):
    keyword_lower = keyword.lower()
    results = []
    for guide in INGREDIENT_PREP_GUIDES:
        haystack = " ".join([guide["name"]] + list(guide["aliases"])).lower()
        if keyword and keyword_lower not in haystack:
            continue
        if category and category != "전체" and guide["category"] != category:
            continue
        results.append(guide)
    return results


def render_home():
    st.title("🍳 스마트 레시피 & 식재료 도우미")
    st.subheader("레시피 탐색, 재료 손질, 쇼핑까지 한 번에 해결하세요!")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("레시피 찾기", use_container_width=True):
            st.session_state.page = "recipe"
    with col2:
        if st.button("재료 손질법 찾기", use_container_width=True):
            st.session_state.page = "prep"
    with col3:
        if st.button("식재료 · 도구 구매", use_container_width=True):
            st.session_state.page = "shopping"
    with col4:
        if st.button("To-Do 리스트", use_container_width=True):
            st.session_state.page = "todo"

    st.markdown("### 주요 기능")
    st.markdown(
        "- 식재료 포함/제외 필터와 태그로 레시피를 정교하게 검색합니다.\n"
        "- 두 가지 계량 단위를 선택하여 원하는 방식으로 재료를 확인합니다.\n"
        "- 재료 손질법을 별도로 검색하고 바로 참고할 수 있습니다.\n"
        "- 레시피에 필요한 재료와 도구를 바로 구매할 수 있는 링크를 제공합니다.\n"
        "- 요리 단계, 손질 작업, 쇼핑 목록을 To-Do 리스트로 정리할 수 있습니다."
    )


def render_recipe_search():
    st.header("레시피 검색")

    keyword = st.text_input("레시피 검색어", placeholder="예: 토마토, 두부, 매콤한 요리")
    all_tags = sorted({tag for recipe in RECIPES for tag in recipe["tags"]})
    include_tags = set(st.multiselect("포함할 태그", options=all_tags))
    exclude_tags = set(st.multiselect("제외할 태그", options=all_tags, key="exclude_tags"))

    all_ingredients = sorted({ing["name"] for recipe in RECIPES for ing in recipe["ingredients"]})
    include_ingredients = set(
        st.multiselect("꼭 포함할 식재료", options=all_ingredients, help="선택한 재료가 모두 들어간 레시피만 표시됩니다.")
    )
    exclude_ingredients = set(
        st.multiselect(
            "제외할 식재료",
            options=all_ingredients,
            key="exclude_ingredients",
            help="선택한 재료가 들어간 레시피는 검색 결과에서 제외됩니다.",
        )
    )

    measurement_mode = st.radio(
        "계량 단위 표시 방식",
        options=["일상 계량", "미터법", "둘 다"],
        horizontal=True,
    )

    filtered_recipes = search_recipes(
        keyword=keyword,
        include_tags=include_tags,
        exclude_tags=exclude_tags,
        include_ingredients=include_ingredients,
        exclude_ingredients=exclude_ingredients,
    )

    if not filtered_recipes:
        st.info("조건에 맞는 레시피가 없습니다. 검색어 또는 필터를 조정해보세요.")
        return

    for recipe in filtered_recipes:
        with st.expander(recipe["name"], expanded=False):
            st.write(recipe["description"])
            show_recipe_details(recipe, measurement_mode)
            if st.button("이 레시피 자세히 보기", key=f"select_{recipe['name']}"):
                st.session_state.selected_recipe = recipe["name"]

    if st.session_state.selected_recipe:
        st.divider()
        selected = next(
            (recipe for recipe in RECIPES if recipe["name"] == st.session_state.selected_recipe), None
        )
        if selected:
            st.subheader(f"📌 선택한 레시피: {selected['name']}")
            show_recipe_details(selected, measurement_mode, detailed=True)
        else:
            st.warning("선택된 레시피 정보를 찾을 수 없습니다.")


def show_recipe_details(recipe: dict, measurement_mode: str, detailed: bool = False):
    st.markdown("#### 재료")
    for item in recipe["ingredients"]:
        line = f"- {item['name']}: "
        if measurement_mode == "일상 계량":
            line += item["quantity_common"]
        elif measurement_mode == "미터법":
            line += item["quantity_metric"]
        else:
            line += f"{item['quantity_common']} / {item['quantity_metric']}"
        line += f" ([구매하기]({item['purchase_url']}))"
        st.markdown(line)

    st.markdown("#### 조리 도구")
    for tool in recipe["tools"]:
        st.markdown(f"- {tool['name']} ([구매하기]({tool['purchase_url']}))")

    st.markdown("#### 조리 순서")
    for idx, step in enumerate(recipe["steps"], start=1):
        st.markdown(f"{idx}. {step}")

    if detailed:
        tag_str = ", ".join(sorted(recipe["tags"]))
        st.caption(f"태그: {tag_str}")
        if st.button("레시피 단계를 To-Do 리스트에 추가", key=f"todo_add_{recipe['name']}"):
            add_recipe_steps_to_todo(recipe)
            st.success("레시피 단계가 To-Do 리스트에 추가되었습니다.")


def render_prep_search():
    st.header("재료 손질법 검색")
    keyword = st.text_input("손질법 검색어", placeholder="예: 토마토, 삼겹살, 허브")
    categories = ["전체"] + sorted({guide["category"] for guide in INGREDIENT_PREP_GUIDES})
    category = st.selectbox("카테고리", options=categories)

    results = search_prep_guides(keyword, category)

    if not results:
        st.info("조건에 맞는 손질법이 없습니다. 다른 검색어를 시도해보세요.")
        return

    for guide in results:
        with st.expander(f"{guide['name']} 손질법", expanded=False):
            st.markdown("**별칭**: " + ", ".join(sorted(guide["aliases"])))
            st.markdown("**카테고리**: " + guide["category"])
            st.markdown("**손질 순서**")
            for idx, step in enumerate(guide["prep"], start=1):
                st.markdown(f"{idx}. {step}")


def aggregate_shopping_items():
    ingredient_links = {}
    tool_links = {}
    for recipe in RECIPES:
        for ing in recipe["ingredients"]:
            ingredient_links.setdefault(ing["name"], ing["purchase_url"])
        for tool in recipe["tools"]:
            tool_links.setdefault(tool["name"], tool["purchase_url"])
    return ingredient_links, tool_links


def render_shopping_page():
    st.header("레시피 재료 & 도구 구매")
    ingredient_links, tool_links = aggregate_shopping_items()

    st.subheader("식재료")
    for name, url in sorted(ingredient_links.items()):
        st.markdown(f"- [{name}]({url})")

    st.subheader("조리 도구")
    for name, url in sorted(tool_links.items()):
        st.markdown(f"- [{name}]({url})")

    st.caption("각 링크는 네이버 쇼핑 검색 페이지로 연결됩니다.")


def append_todo_item(title: str, category: str, related_recipe: str | None):
    st.session_state.todos.append(
        {
            "id": uuid.uuid4().hex,
            "title": title,
            "category": category,
            "related_recipe": related_recipe,
            "done": False,
        }
    )


def add_recipe_steps_to_todo(recipe: dict):
    for idx, step in enumerate(recipe["steps"], start=1):
        append_todo_item(
            title=f"{recipe['name']} - 단계 {idx}: {step}",
            category="레시피 준비",
            related_recipe=recipe["name"],
        )


def render_todo_page():
    st.header("요리 준비 To-Do 리스트")
    st.caption("레시피 진행, 재료 손질, 쇼핑 작업을 목록으로 정리해보세요.")

    with st.form("todo_form", clear_on_submit=True):
        title = st.text_input("할 일", placeholder="예: 토마토 손질하기")
        category = st.selectbox("카테고리", options=["레시피 준비", "재료 손질", "쇼핑", "기타"])
        related_recipe = st.selectbox("관련 레시피", options=["없음"] + [recipe["name"] for recipe in RECIPES])
        submitted = st.form_submit_button("할 일 추가")

    if submitted:
        if title.strip():
            append_todo_item(
                title=title.strip(),
                category=category,
                related_recipe=None if related_recipe == "없음" else related_recipe,
            )
            st.success("할 일을 추가했습니다.")
        else:
            st.warning("할 일 내용을 입력해주세요.")

    if not st.session_state.todos:
        st.info("등록된 할 일이 없습니다. 레시피 단계나 직접 할 일을 추가해보세요.")
        return

    status_filter = st.radio("표시 옵션", options=["전체", "미완료", "완료"], horizontal=True)
    category_filter = st.multiselect(
        "카테고리 필터",
        options=["레시피 준비", "재료 손질", "쇼핑", "기타"],
        help="선택하지 않으면 모든 카테고리를 표시합니다.",
    )

    filtered = []
    for item in st.session_state.todos:
        if status_filter == "미완료" and item["done"]:
            continue
        if status_filter == "완료" and not item["done"]:
            continue
        if category_filter and item["category"] not in category_filter:
            continue
        filtered.append(item)

    if not filtered:
        st.info("선택한 조건에 맞는 할 일이 없습니다.")
        return

    for item in filtered:
        cols = st.columns([0.1, 0.6, 0.2, 0.1])
        with cols[0]:
            done = st.checkbox("", value=item["done"], key=f"todo_done_{item['id']}")
            item["done"] = done
        with cols[1]:
            st.write(item["title"])
            meta = f"카테고리: {item['category']}"
            if item["related_recipe"]:
                meta += f" · 관련 레시피: {item['related_recipe']}"
            st.caption(meta)
        with cols[2]:
            if item["done"]:
                st.success("완료")
            else:
                st.info("진행 중")
        with cols[3]:
            if st.button("삭제", key=f"todo_delete_{item['id']}"):
                st.session_state.todos = [t for t in st.session_state.todos if t["id"] != item["id"]]
                st.experimental_rerun()


def render_top_nav():
    st.sidebar.title("빠른 이동")
    page = st.sidebar.radio(
        "메뉴",
        options={
            "home": "홈",
            "recipe": "레시피 검색",
            "prep": "재료 손질법",
            "shopping": "구매 링크",
            "todo": "To-Do 리스트",
        },
        index=["home", "recipe", "prep", "shopping", "todo"].index(st.session_state.page),
        format_func=lambda key: {
            "home": "홈",
            "recipe": "레시피 검색",
            "prep": "재료 손질법",
            "shopping": "구매 링크",
            "todo": "To-Do 리스트",
        }[key],
    )
    st.session_state.page = page
    if st.sidebar.button("홈으로"):
        st.session_state.page = "home"
        st.session_state.selected_recipe = None


def main():
    render_top_nav()

    page = st.session_state.page
    if page == "home":
        render_home()
    elif page == "recipe":
        render_recipe_search()
    elif page == "prep":
        render_prep_search()
    elif page == "shopping":
        render_shopping_page()
    elif page == "todo":
        render_todo_page()
    else:
        st.error("알 수 없는 페이지입니다.")


if __name__ == "__main__":
    main()


# 'requests' 라이브러리를 사용하여 외부 API에 사진을 보내는 예시 컨셉

import requests

PLANT_ID_API_URL = "외부_식물_인식_API_주소" # 예시 URL
API_KEY = "당신의_API_키"
IMAGE_PATH = "사용자가_업로드한_사진.jpg"

def identify_plant(image_path):
    """사진 파일을 외부 API로 전송하고 식물 이름을 받아옵니다."""
    try:
        # 사진 파일을 열고 API 요청에 맞게 준비
        with open(image_path, 'rb') as image_file:
            files = {'image': image_file}
            headers = {'Authorization': f'Bearer {API_KEY}'}

            # API에 POST 요청 전송
            response = requests.post(
                PLANT_ID_API_URL, 
                files=files, 
                headers=headers
            )
            response.raise_for_status() # HTTP 오류 발생 시 예외 처리

            result = response.json()
            
            # API 응답에서 식물 이름 추출 (API 구조에 따라 달라짐)
            plant_name = result.get('identification', {}).get('scientific_name', '식별 실패')
            
            return f"식별된 식물 이름: {plant_name}"

    except requests.exceptions.RequestException as e:
        return f"API 호출 중 오류 발생: {e}"
    except Exception as e:
        return f"처리 중 예상치 못한 오류 발생: {e}"

# print(identify_plant(IMAGE_PATH))

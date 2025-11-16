#!/usr/bin/env python3
"""
LLM Models Config Client
API 서버에서 최신 JSON 설정을 가져오는 클라이언트 스크립트
"""

import requests
import json
import sys
from datetime import datetime

class LLMConfigClient:
    def __init__(self, base_url='http://localhost:5000'):
        """
        초기화
        Args:
            base_url: API 서버 URL
        """
        self.base_url = base_url
        
    def fetch_full_config(self, save_to_file=None):
        """전체 설정 가져오기"""
        try:
            response = requests.get(f'{self.base_url}/api/config')
            response.raise_for_status()
            config = response.json()
            
            if save_to_file:
                with open(save_to_file, 'w', encoding='utf-8') as f:
                    json.dump(config, f, indent=2, ensure_ascii=False)
                print(f"✅ 설정 파일이 저장되었습니다: {save_to_file}")
            
            return config
        except requests.exceptions.RequestException as e:
            print(f"❌ 요청 실패: {e}")
            return None
    
    def download_config(self, output_file=None):
        """JSON 파일 다운로드"""
        try:
            response = requests.get(f'{self.base_url}/api/config/download')
            response.raise_for_status()
            
            if not output_file:
                output_file = f'llm_models_config_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
            
            with open(output_file, 'wb') as f:
                f.write(response.content)
            print(f"✅ 파일이 다운로드되었습니다: {output_file}")
            return output_file
        except requests.exceptions.RequestException as e:
            print(f"❌ 다운로드 실패: {e}")
            return None
    
    def get_current_models(self):
        """현재 모델 목록 가져오기"""
        try:
            response = requests.get(f'{self.base_url}/api/models/current')
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ 요청 실패: {e}")
            return None
    
    def get_vendor_models(self, vendor):
        """특정 벤더 모델 가져오기"""
        try:
            response = requests.get(f'{self.base_url}/api/models/vendor/{vendor}')
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ 요청 실패: {e}")
            return None
    
    def search_models(self, query):
        """모델 검색"""
        try:
            response = requests.get(f'{self.base_url}/api/search', params={'q': query})
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ 검색 실패: {e}")
            return None
    
    def get_metadata(self):
        """메타데이터 가져오기"""
        try:
            response = requests.get(f'{self.base_url}/api/metadata')
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ 요청 실패: {e}")
            return None
    
    def health_check(self):
        """서버 상태 확인"""
        try:
            response = requests.get(f'{self.base_url}/health')
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ 서버 연결 실패: {e}")
            return None

def main():
    """메인 함수"""
    if len(sys.argv) < 2:
        print("사용법:")
        print("  python client_fetch.py download [파일명]")
        print("  python client_fetch.py config [저장파일명]")
        print("  python client_fetch.py current")
        print("  python client_fetch.py vendor <벤더명>")
        print("  python client_fetch.py search <검색어>")
        print("  python client_fetch.py metadata")
        print("  python client_fetch.py health")
        return
    
    client = LLMConfigClient()
    command = sys.argv[1]
    
    if command == 'download':
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
        client.download_config(output_file)
    
    elif command == 'config':
        save_file = sys.argv[2] if len(sys.argv) > 2 else None
        config = client.fetch_full_config(save_file)
        if config and not save_file:
            print(json.dumps(config, indent=2, ensure_ascii=False))
    
    elif command == 'current':
        models = client.get_current_models()
        if models:
            print(json.dumps(models, indent=2, ensure_ascii=False))
    
    elif command == 'vendor':
        if len(sys.argv) < 3:
            print("❌ 벤더명을 입력하세요")
            return
        vendor = sys.argv[2]
        models = client.get_vendor_models(vendor)
        if models:
            print(json.dumps(models, indent=2, ensure_ascii=False))
    
    elif command == 'search':
        if len(sys.argv) < 3:
            print("❌ 검색어를 입력하세요")
            return
        query = sys.argv[2]
        results = client.search_models(query)
        if results:
            print(json.dumps(results, indent=2, ensure_ascii=False))
    
    elif command == 'metadata':
        metadata = client.get_metadata()
        if metadata:
            print(json.dumps(metadata, indent=2, ensure_ascii=False))
    
    elif command == 'health':
        status = client.health_check()
        if status:
            print(json.dumps(status, indent=2, ensure_ascii=False))
    
    else:
        print(f"❌ 알 수 없는 명령어: {command}")

if __name__ == '__main__':
    main()

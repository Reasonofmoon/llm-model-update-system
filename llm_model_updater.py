#!/usr/bin/env python3
"""
LLM Model Registry Updater
모델 정보를 업데이트하고 README를 자동으로 재생성하는 스크립트
"""

import json
import datetime
from typing import Dict, List, Any
import os
import sys

class LLMModelUpdater:
    def __init__(self, config_file='llm_models_config.json'):
        """
        초기화
        Args:
            config_file: JSON 설정 파일 경로
        """
        self.config_file = config_file
        self.config = self.load_config()
        
    def load_config(self) -> Dict:
        """설정 파일 로드"""
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"❌ 설정 파일을 찾을 수 없습니다: {self.config_file}")
            sys.exit(1)
        except json.JSONDecodeError as e:
            print(f"❌ JSON 파싱 오류: {e}")
            sys.exit(1)
            
    def save_config(self):
        """설정 파일 저장"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
        print(f"✅ 설정 파일이 업데이트되었습니다: {self.config_file}")
        
    def add_model(self, vendor: str, model_info: Dict):
        """
        새 모델 추가
        Args:
            vendor: 벤더 이름 (예: 'openai', 'google')
            model_info: 모델 정보 딕셔너리
        """
        if vendor not in self.config['models']['current']:
            self.config['models']['current'][vendor] = {
                "vendor": vendor.capitalize(),
                "models": []
            }
        
        # 중복 확인
        for model in self.config['models']['current'][vendor]['models']:
            if model['api_name'] == model_info['api_name']:
                print(f"⚠️ 이미 존재하는 모델입니다: {model_info['api_name']}")
                return
                
        self.config['models']['current'][vendor]['models'].append(model_info)
        print(f"✅ 새 모델이 추가되었습니다: {model_info['name']}")
        
    def move_to_legacy(self, vendor: str, api_name: str):
        """
        현재 모델을 Legacy로 이동
        Args:
            vendor: 벤더 이름
            api_name: API 모델명
        """
        if vendor not in self.config['models']['current']:
            print(f"❌ 벤더를 찾을 수 없습니다: {vendor}")
            return
            
        current_models = self.config['models']['current'][vendor]['models']
        model_to_move = None
        
        for i, model in enumerate(current_models):
            if model['api_name'] == api_name:
                model_to_move = current_models.pop(i)
                break
                
        if model_to_move:
            if vendor not in self.config['models']['legacy']:
                self.config['models']['legacy'][vendor] = []
            self.config['models']['legacy'][vendor].append(model_to_move['name'])
            print(f"✅ {model_to_move['name']}이(가) Legacy로 이동되었습니다")
        else:
            print(f"❌ 모델을 찾을 수 없습니다: {api_name}")
            
    def update_metadata(self):
        """메타데이터 업데이트 (버전, 날짜 등)"""
        current_version = self.config['metadata']['version']
        major, minor = map(int, current_version.split('.'))
        
        # 버전 증가
        self.config['metadata']['version'] = f"{major}.{minor + 1}"
        self.config['metadata']['last_updated'] = datetime.datetime.now().strftime('%Y-%m-%d')
        
        # 다음 리뷰 날짜 계산
        months_ahead = self.config['metadata']['update_cycle_months']
        next_review = datetime.datetime.now() + datetime.timedelta(days=30 * months_ahead)
        self.config['metadata']['next_review'] = next_review.strftime('%Y-%m-%d')
        
        print(f"✅ 메타데이터가 업데이트되었습니다 (버전 {self.config['metadata']['version']})")
        
    def generate_readme(self, output_file='LLM_API_MODELS_README.md'):
        """README 파일 자동 생성"""
        readme_content = self._generate_readme_content()
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(readme_content)
        print(f"✅ README 파일이 생성되었습니다: {output_file}")
        
    def _generate_readme_content(self) -> str:
        """README 내용 생성"""
        metadata = self.config['metadata']
        models = self.config['models']
        
        content = f"""# LLM API 모델명 가이드 (Model Name Reference)

> 최종 업데이트: {metadata['last_updated']}
> 
> 이 문서는 LLM API 호출 시 사용되는 공식 모델명을 정리한 레퍼런스입니다.

## 📌 업데이트 정보

| 버전 | 업데이트 날짜 | 주요 변경사항 |
|------|------------|-----------|
| {metadata['version']} | {metadata['last_updated']} | 자동 생성됨 |

---

## 🚀 최신 LLM API 모델명 ({datetime.datetime.now().strftime('%Y년 %m월')} 기준)

"""
        
        # 현재 모델들
        for vendor_key, vendor_data in models['current'].items():
            content += f"### {vendor_data['vendor']}\n```yaml\n최신 모델:\n"
            for model in vendor_data['models']:
                content += f"  - {model['name']:<25} # {model['description']}\n"
            content += "```\n\n"
            
        # Legacy 모델들
        content += "---\n\n## ⚠️ Legacy 모델 (비추천 - 이전 세대)\n\n"
        
        for vendor, models_list in models['legacy'].items():
            vendor_name = vendor.capitalize()
            content += f"### {vendor_name} Legacy\n```yaml\n구형 모델:\n"
            for model in models_list:
                content += f"  - {model}\n"
            content += "```\n\n"
            
        content += f"""
---

*Last updated: {metadata['last_updated']}*
*Next review: {metadata['next_review']}*
"""
        return content
        
    def interactive_update(self):
        """대화형 업데이트 모드"""
        while True:
            print("\n" + "="*50)
            print("LLM 모델 레지스트리 업데이터")
            print("="*50)
            print("1. 새 모델 추가")
            print("2. 모델을 Legacy로 이동")
            print("3. 메타데이터 업데이트")
            print("4. README 재생성")
            print("5. 저장 및 종료")
            print("6. 저장하지 않고 종료")
            
            choice = input("\n선택하세요 (1-6): ").strip()
            
            if choice == '1':
                self._add_model_interactive()
            elif choice == '2':
                self._move_to_legacy_interactive()
            elif choice == '3':
                self.update_metadata()
            elif choice == '4':
                self.generate_readme()
            elif choice == '5':
                self.save_config()
                self.generate_readme()
                print("✅ 모든 변경사항이 저장되었습니다.")
                break
            elif choice == '6':
                print("❌ 변경사항을 저장하지 않고 종료합니다.")
                break
            else:
                print("❌ 잘못된 선택입니다.")
                
    def _add_model_interactive(self):
        """대화형 모델 추가"""
        print("\n새 모델 추가")
        vendor = input("벤더 (openai/google/anthropic/meta/xai/deepseek/qwen/opensource): ").strip().lower()
        
        model_info = {
            "name": input("모델 이름: ").strip(),
            "api_name": input("API 이름: ").strip(),
            "tier": input("티어 (premium/standard/balanced/fast/opensource/korean/reasoning): ").strip(),
            "release_date": input("출시일 (YYYY-MM): ").strip(),
            "description": input("설명: ").strip()
        }
        
        self.add_model(vendor, model_info)
        
    def _move_to_legacy_interactive(self):
        """대화형 Legacy 이동"""
        print("\n모델을 Legacy로 이동")
        vendor = input("벤더: ").strip().lower()
        
        if vendor in self.config['models']['current']:
            print("\n현재 모델 목록:")
            for model in self.config['models']['current'][vendor]['models']:
                print(f"  - {model['api_name']}: {model['name']}")
                
        api_name = input("Legacy로 이동할 API 이름: ").strip()
        self.move_to_legacy(vendor, api_name)
        
def main():
    """메인 함수"""
    updater = LLMModelUpdater()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == 'update':
            updater.interactive_update()
        elif command == 'generate':
            updater.generate_readme()
        elif command == 'version':
            updater.update_metadata()
            updater.save_config()
        else:
            print("사용법: python llm_model_updater.py [update|generate|version]")
    else:
        # 인자 없이 실행하면 대화형 모드
        updater.interactive_update()

if __name__ == "__main__":
    main()
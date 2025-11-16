#!/usr/bin/env python3
"""
LLM Models Config API Server
사용자 요청 시 최신 JSON 설정 파일을 제공하는 API 서버
"""

from flask import Flask, jsonify, send_file, request
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)  # CORS 활성화

CONFIG_FILE = 'llm_models_config.json'

def load_config():
    """설정 파일 로드"""
    try:
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"error": "Config file not found"}
    except json.JSONDecodeError:
        return {"error": "Invalid JSON format"}

@app.route('/')
def home():
    """API 홈페이지"""
    return jsonify({
        "service": "LLM Models Config API",
        "version": "1.0",
        "endpoints": {
            "/api/config": "전체 설정 JSON 반환",
            "/api/config/download": "JSON 파일 다운로드",
            "/api/models/current": "현재 모델 목록만 반환",
            "/api/models/legacy": "Legacy 모델 목록만 반환",
            "/api/models/vendor/<vendor>": "특정 벤더의 모델 반환",
            "/api/metadata": "메타데이터만 반환",
            "/health": "서버 상태 확인"
        }
    })

@app.route('/api/config', methods=['GET'])
def get_config():
    """전체 설정 JSON 반환"""
    config = load_config()
    return jsonify(config)

@app.route('/api/config/download', methods=['GET'])
def download_config():
    """JSON 파일 직접 다운로드"""
    try:
        return send_file(
            CONFIG_FILE,
            mimetype='application/json',
            as_attachment=True,
            download_name=f'llm_models_config_{datetime.now().strftime("%Y%m%d")}.json'
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/models/current', methods=['GET'])
def get_current_models():
    """현재 모델 목록만 반환"""
    config = load_config()
    return jsonify(config.get('models', {}).get('current', {}))

@app.route('/api/models/legacy', methods=['GET'])
def get_legacy_models():
    """Legacy 모델 목록만 반환"""
    config = load_config()
    return jsonify(config.get('models', {}).get('legacy', {}))

@app.route('/api/models/vendor/<vendor>', methods=['GET'])
def get_vendor_models(vendor):
    """특정 벤더의 모델 반환"""
    config = load_config()
    vendor_lower = vendor.lower()
    
    current = config.get('models', {}).get('current', {}).get(vendor_lower, {})
    legacy = config.get('models', {}).get('legacy', {}).get(vendor_lower, [])
    
    return jsonify({
        "vendor": vendor,
        "current": current,
        "legacy": legacy
    })

@app.route('/api/metadata', methods=['GET'])
def get_metadata():
    """메타데이터만 반환"""
    config = load_config()
    return jsonify(config.get('metadata', {}))

@app.route('/api/deprecation', methods=['GET'])
def get_deprecation_schedule():
    """지원 종료 일정 반환"""
    config = load_config()
    return jsonify(config.get('deprecation_schedule', {}))

@app.route('/health', methods=['GET'])
def health_check():
    """서버 상태 확인"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "config_exists": os.path.exists(CONFIG_FILE)
    })

@app.route('/api/search', methods=['GET'])
def search_models():
    """모델 검색 (쿼리 파라미터: q)"""
    query = request.args.get('q', '').lower()
    if not query:
        return jsonify({"error": "Query parameter 'q' is required"}), 400
    
    config = load_config()
    results = []
    
    for vendor_key, vendor_data in config.get('models', {}).get('current', {}).items():
        for model in vendor_data.get('models', []):
            if (query in model.get('name', '').lower() or 
                query in model.get('api_name', '').lower() or
                query in model.get('description', '').lower()):
                results.append({
                    "vendor": vendor_data.get('vendor', vendor_key),
                    **model
                })
    
    return jsonify({
        "query": query,
        "count": len(results),
        "results": results
    })

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 LLM Models Config API Server Starting...")
    print("=" * 60)
    print(f"📁 Config file: {CONFIG_FILE}")
    print(f"🌐 Server URL: http://localhost:5000")
    print(f"📖 API Docs: http://localhost:5000/")
    print("=" * 60)
    
    app.run(host='0.0.0.0', port=5000, debug=True)

import os
import sys

# 添加当前目录到 Python 路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, request, jsonify
from flask_cors import CORS
from config.config import DevelopmentConfig
from config.db import db

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

# 初始化CORS，允许跨域请求
CORS(app)

# 确保上传目录存在
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# 初始化数据库
db.init_app(app)

# 导入模型
from models import ApiSource, ApiFile, ApiEndpoint, ApiTag, ApiEndpointTag

# 初始化数据库
with app.app_context():
    db.create_all()

# 路由
@app.route('/api/endpoints', methods=['GET'])
def get_endpoints():
    endpoints = ApiEndpoint.query.all()
    return jsonify([{
        'id': e.id,
        'url': e.url,
        'method': e.method,
        'name': e.name,
        'file_path': e.api_file.file_path
    } for e in endpoints])

@app.route('/api/sources', methods=['GET'])
def get_sources():
    sources = ApiSource.query.all()
    return jsonify([{
        'id': s.id,
        'name': s.name,
        'description': s.description
    } for s in sources])

@app.route('/api/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if file and '.' in file.filename and file.filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']:
        filename = file.filename
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        return jsonify({'message': 'File uploaded successfully', 'filename': filename}), 200
    return jsonify({'error': 'File type not allowed'}), 400

@app.route('/api/compare', methods=['GET'])
def compare_endpoints():
    source1 = request.args.get('source1')
    source2 = request.args.get('source2')
    
    if not source1 or not source2:
        return jsonify({'error': 'Missing source parameters'}), 400
    
    # 从数据库查询两个数据源的接口
    source1_obj = ApiSource.query.filter_by(name=source1).first()
    source2_obj = ApiSource.query.filter_by(name=source2).first()
    
    if not source1_obj or not source2_obj:
        return jsonify({'error': 'Invalid source parameters'}), 400
    
    # 获取 source1 的接口
    source1_endpoints = ApiEndpoint.query.join(ApiFile).filter(ApiFile.source_id == source1_obj.id).all()
    source1_endpoint_map = {(e.url, e.method): e for e in source1_endpoints}
    
    # 获取 source2 的接口
    source2_endpoints = ApiEndpoint.query.join(ApiFile).filter(ApiFile.source_id == source2_obj.id).all()
    source2_endpoint_map = {(e.url, e.method): e for e in source2_endpoints}
    
    # 计算差异
    only_source1 = []
    for (url, method), endpoint in source1_endpoint_map.items():
        if (url, method) not in source2_endpoint_map:
            only_source1.append({
                'url': url,
                'method': method,
                'name': endpoint.name
            })
    
    only_source2 = []
    for (url, method), endpoint in source2_endpoint_map.items():
        if (url, method) not in source1_endpoint_map:
            only_source2.append({
                'url': url,
                'method': method,
                'name': endpoint.name
            })
    
    diff = {
        'only_source1': only_source1,
        'only_source2': only_source2
    }
    
    return jsonify(diff)

@app.route('/api/search', methods=['GET'])
def search_endpoints():
    query = request.args.get('q', '')
    
    # 从数据库查询接口
    endpoints = ApiEndpoint.query.all()
    
    # 转换为字典列表
    result = []
    for endpoint in endpoints:
        result.append({
            'url': endpoint.url,
            'method': endpoint.method,
            'name': endpoint.name,
            'file_path': endpoint.api_file.file_path
        })
    
    # 过滤结果
    if query:
        query = query.lower()
        result = [
            e for e in result 
            if query in e['url'].lower() or query in e['name'].lower()
        ]
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)

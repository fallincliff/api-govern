import os
import sys

# 添加 api_govern 目录到 Python 路径
current_file = os.path.abspath(__file__)
api_govern_dir = os.path.join(os.path.dirname(current_file), 'api_govern', 'backend', 'api_govern')
sys.path.append(api_govern_dir)

from config.config import DevelopmentConfig
from config.db import db
from models import ApiSource, ApiFile, ApiEndpoint, ApiTag, ApiEndpointTag
from app import app
from sqlalchemy import text

def check_data():
    print(f'使用的数据库: {DevelopmentConfig.SQLALCHEMY_DATABASE_URI}')
    
    with app.app_context():
        print('=== 检查数据库数据 ===')
        print(f'数据源数量: {ApiSource.query.count()}')
        print(f'文件数量: {ApiFile.query.count()}')
        print(f'接口数量: {ApiEndpoint.query.count()}')
        print(f'标签数量: {ApiTag.query.count()}')
        print(f'标签关联数量: {ApiEndpointTag.query.count()}')
        
        # 使用原生SQL查询验证数据
        print('\n=== 使用原生SQL查询验证数据 ===')
        try:
            # 查询数据源
            sources_result = db.session.execute(text('SELECT * FROM api_sources')).fetchall()
            print(f'原生SQL查询数据源数量: {len(sources_result)}')
            for source in sources_result:
                print(f'ID: {source[0]}, Name: {source[1]}, Description: {source[2]}')
            
            # 查询接口
            endpoints_result = db.session.execute(text('SELECT * FROM api_endpoints LIMIT 10')).fetchall()
            print(f'\n原生SQL查询接口数量: {len(endpoints_result)}')
            for endpoint in endpoints_result:
                print(f'ID: {endpoint[0]}, URL: {endpoint[2]}, Method: {endpoint[3]}, Name: {endpoint[4]}')
                
        except Exception as e:
            print(f'原生SQL查询失败: {e}')
        
        print('\n=== 数据源详情 ===')
        sources = ApiSource.query.all()
        for source in sources:
            print(f'ID: {source.id}, Name: {source.name}, Description: {source.description}')
        
        print('\n=== 接口详情 ===')
        endpoints = ApiEndpoint.query.limit(10).all()
        for endpoint in endpoints:
            file = ApiFile.query.get(endpoint.file_id)
            source = ApiSource.query.get(file.source_id)
            print(f'URL: {endpoint.url}, Method: {endpoint.method}, Name: {endpoint.name}, Source: {source.name}, File: {file.file_path}')

if __name__ == '__main__':
    check_data()
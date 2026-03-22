import os
import sys

# 添加 api_govern 目录到 Python 路径
current_file = os.path.abspath(__file__)
utils_dir = os.path.dirname(current_file)
api_govern_dir = os.path.dirname(utils_dir)
sys.path.append(api_govern_dir)

from config.config import DevelopmentConfig
from config.db import db
from models import ApiSource, ApiFile, ApiEndpoint, ApiTag, ApiEndpointTag
from app import app

print(f'使用的数据库: {DevelopmentConfig.SQLALCHEMY_DATABASE_URI}')

# 测试数据
test_data = {
    'code': {
        'files': [
            'resources/yaml/api1.yaml',
            'resources/yaml/api2.yaml'
        ],
        'endpoints': [
            {'url': '/api/users', 'method': 'GET', 'name': '获取用户列表', 'tags': ['用户管理'], 'file': 'resources/yaml/api1.yaml'},
            {'url': '/api/users', 'method': 'POST', 'name': '创建用户', 'tags': ['用户管理'], 'file': 'resources/yaml/api1.yaml'},
            {'url': '/api/users/{id}', 'method': 'GET', 'name': '获取用户详情', 'tags': ['用户管理'], 'file': 'resources/yaml/api1.yaml'},
            {'url': '/api/products', 'method': 'GET', 'name': '获取产品列表', 'tags': ['产品管理'], 'file': 'resources/yaml/api2.yaml'},
            {'url': '/api/products', 'method': 'POST', 'name': '创建产品', 'tags': ['产品管理'], 'file': 'resources/yaml/api2.yaml'}
        ]
    },
    'dev': {
        'files': [
            'dev/api1.yaml',
            'dev/api2.yaml'
        ],
        'endpoints': [
            {'url': '/api/users', 'method': 'GET', 'name': '获取用户列表', 'tags': ['用户管理'], 'file': 'dev/api1.yaml'},
            {'url': '/api/users', 'method': 'POST', 'name': '创建用户', 'tags': ['用户管理'], 'file': 'dev/api1.yaml'},
            {'url': '/api/users/{id}', 'method': 'PUT', 'name': '更新用户', 'tags': ['用户管理'], 'file': 'dev/api1.yaml'},
            {'url': '/api/products', 'method': 'GET', 'name': '获取产品列表', 'tags': ['产品管理'], 'file': 'dev/api2.yaml'},
            {'url': '/api/products/{id}', 'method': 'GET', 'name': '获取产品详情', 'tags': ['产品管理'], 'file': 'dev/api2.yaml'}
        ]
    },
    'master': {
        'files': [
            'master/api1.yaml',
            'master/api2.yaml'
        ],
        'endpoints': [
            {'url': '/api/users', 'method': 'GET', 'name': '获取用户列表', 'tags': ['用户管理'], 'file': 'master/api1.yaml'},
            {'url': '/api/users/{id}', 'method': 'GET', 'name': '获取用户详情', 'tags': ['用户管理'], 'file': 'master/api1.yaml'},
            {'url': '/api/users/{id}', 'method': 'PUT', 'name': '更新用户', 'tags': ['用户管理'], 'file': 'master/api1.yaml'},
            {'url': '/api/products', 'method': 'GET', 'name': '获取产品列表', 'tags': ['产品管理'], 'file': 'master/api2.yaml'},
            {'url': '/api/products', 'method': 'POST', 'name': '创建产品', 'tags': ['产品管理'], 'file': 'master/api2.yaml'},
            {'url': '/api/products/{id}', 'method': 'DELETE', 'name': '删除产品', 'tags': ['产品管理'], 'file': 'master/api2.yaml'}
        ]
    }
}

def generate_test_data():
    with app.app_context():
        # 清空现有数据
        print('正在清空现有数据...')
        db.session.query(ApiEndpointTag).delete()
        db.session.query(ApiEndpoint).delete()
        db.session.query(ApiFile).delete()
        db.session.query(ApiTag).delete()
        db.session.query(ApiSource).delete()
        db.session.commit()
        print('数据清空完成！')
        
        # 创建数据源
        print('正在创建数据源...')
        sources = {}
        for source_name, source_data in test_data.items():
            source = ApiSource(name=source_name, description=f'{source_name} 分支')
            db.session.add(source)
            db.session.commit()
            sources[source_name] = source
            print(f'创建数据源: {source_name}')
        print('数据源创建完成！')
        
        # 创建文件和接口
        for source_name, source_data in test_data.items():
            source = sources[source_name]
            print(f'正在处理数据源: {source_name}')
            
            # 创建文件
            files = {}
            for file_path in source_data['files']:
                file = ApiFile(source_id=source.id, file_path=file_path)
                db.session.add(file)
                db.session.commit()
                files[file_path] = file
                print(f'创建文件: {file_path}')
            
            # 创建接口和标签
            for endpoint_data in source_data['endpoints']:
                # 检查接口是否已存在
                existing_endpoint = ApiEndpoint.query.filter_by(
                    url=endpoint_data['url'],
                    method=endpoint_data['method']
                ).first()
                
                if existing_endpoint:
                    # 接口已存在，跳过
                    print(f'接口已存在，跳过: {endpoint_data["url"]} {endpoint_data["method"]}')
                    continue
                
                file = files[endpoint_data['file']]
                endpoint = ApiEndpoint(
                    file_id=file.id,
                    url=endpoint_data['url'],
                    method=endpoint_data['method'],
                    name=endpoint_data['name']
                )
                db.session.add(endpoint)
                db.session.commit()
                print(f'创建接口: {endpoint_data["url"]} {endpoint_data["method"]}')
                
                # 创建标签
                for tag_name in endpoint_data['tags']:
                    tag = ApiTag.query.filter_by(name=tag_name).first()
                    if not tag:
                        tag = ApiTag(name=tag_name)
                        db.session.add(tag)
                        db.session.commit()
                        print(f'创建标签: {tag_name}')
                    
                    # 检查标签关联是否已存在
                    existing_tagging = ApiEndpointTag.query.filter_by(
                        endpoint_id=endpoint.id,
                        tag_id=tag.id
                    ).first()
                    
                    if not existing_tagging:
                        # 创建接口标签关联
                        endpoint_tag = ApiEndpointTag(endpoint_id=endpoint.id, tag_id=tag.id)
                        db.session.add(endpoint_tag)
                        print(f'创建标签关联: {endpoint_data["url"]} -> {tag_name}')
            
            db.session.commit()
            print(f'数据源 {source_name} 处理完成！')
        
        # 验证数据
        print('\n验证数据插入情况:')
        print(f'数据源数量: {ApiSource.query.count()}')
        print(f'文件数量: {ApiFile.query.count()}')
        print(f'接口数量: {ApiEndpoint.query.count()}')
        print(f'标签数量: {ApiTag.query.count()}')
        print(f'标签关联数量: {ApiEndpointTag.query.count()}')
        
        print('\n测试数据生成成功！')

if __name__ == '__main__':
    generate_test_data()

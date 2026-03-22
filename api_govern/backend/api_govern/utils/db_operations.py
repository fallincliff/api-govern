from config.db import db
from models import ApiSource, ApiFile, ApiEndpoint, ApiTag, ApiEndpointTag

def get_or_create_source(name, description):
    """获取或创建数据源"""
    source = ApiSource.query.filter_by(name=name).first()
    if not source:
        source = ApiSource(name=name, description=description)
        db.session.add(source)
        db.session.commit()
    return source

def get_or_create_file(source_id, file_path):
    """获取或创建文件"""
    file = ApiFile.query.filter_by(source_id=source_id, file_path=file_path).first()
    if not file:
        file = ApiFile(source_id=source_id, file_path=file_path)
        db.session.add(file)
        db.session.commit()
    return file

def get_or_create_tag(name):
    """获取或创建标签"""
    tag = ApiTag.query.filter_by(name=name).first()
    if not tag:
        tag = ApiTag(name=name)
        db.session.add(tag)
        db.session.commit()
    return tag

def add_endpoint(file_id, url, method, name, tags):
    """添加接口"""
    # 检查接口是否已存在
    existing = ApiEndpoint.query.filter_by(url=url, method=method).first()
    if existing:
        return existing
    
    endpoint = ApiEndpoint(file_id=file_id, url=url, method=method, name=name)
    db.session.add(endpoint)
    db.session.commit()
    
    # 添加标签关联
    for tag_name in tags:
        tag = get_or_create_tag(tag_name)
        endpoint_tag = ApiEndpointTag(endpoint_id=endpoint.id, tag_id=tag.id)
        db.session.add(endpoint_tag)
    
    db.session.commit()
    return endpoint

def import_endpoints_from_data(source_name, source_description, endpoints_data):
    """从数据导入接口"""
    source = get_or_create_source(source_name, source_description)
    
    for data in endpoints_data:
        file_path = data.get('file_path', '')
        url = data.get('url', '')
        method = data.get('method', '')
        name = data.get('name', '')
        tags = data.get('tags', [])
        
        if url and method:
            file = get_or_create_file(source.id, file_path)
            add_endpoint(file.id, url, method, name, tags)

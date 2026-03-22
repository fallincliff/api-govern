import yaml
import os

def parse_yaml_file(file_path):
    """解析YAML文件，提取接口信息"""
    endpoints = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
            
        # 假设YAML文件遵循OpenAPI规范
        if 'paths' in data:
            paths = data['paths']
            for path, methods in paths.items():
                for method, details in methods.items():
                    if isinstance(details, dict):
                        endpoint = {
                            'url': path,
                            'method': method.upper(),
                            'name': details.get('summary', ''),
                            'tags': details.get('tags', [])
                        }
                        endpoints.append(endpoint)
    except Exception as e:
        print(f"Error parsing {file_path}: {e}")
    return endpoints

def parse_directory(directory):
    """解析目录下所有YAML文件"""
    all_endpoints = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(('.yaml', '.yml')):
                file_path = os.path.join(root, file)
                endpoints = parse_yaml_file(file_path)
                for endpoint in endpoints:
                    endpoint['file_path'] = file_path
                all_endpoints.extend(endpoints)
    return all_endpoints

import os
import sys

# 添加 api_govern 目录到 Python 路径
current_file = os.path.abspath(__file__)
api_govern_dir = os.path.join(os.path.dirname(current_file), 'api_govern', 'backend', 'api_govern')
sys.path.append(api_govern_dir)

from config.config import DevelopmentConfig
from config.db import db
from app import app
from sqlalchemy import text

def check_db_connection():
    print('=== 检查数据库连接 ===')
    print(f'Database URI: {DevelopmentConfig.SQLALCHEMY_DATABASE_URI}')
    
    with app.app_context():
        try:
            # 测试数据库连接
            db.session.execute(text('SELECT 1'))
            print('数据库连接成功！')
            
            # 检查表是否存在
            print('\n=== 检查表是否存在 ===')
            tables = ['api_sources', 'api_files', 'api_endpoints', 'api_tags', 'api_endpoint_tags']
            for table in tables:
                result = db.session.execute(text(f"SHOW TABLES LIKE '{table}'"))
                if result.fetchone():
                    print(f'表 {table} 存在')
                else:
                    print(f'表 {table} 不存在')
            
        except Exception as e:
            print(f'数据库连接失败: {e}')

if __name__ == '__main__':
    check_db_connection()
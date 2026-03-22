-- 数据源表
CREATE TABLE IF NOT EXISTS api_sources (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    description VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 文件表
CREATE TABLE IF NOT EXISTS api_files (
    id INT AUTO_INCREMENT PRIMARY KEY,
    source_id INT NOT NULL,
    file_path VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (source_id) REFERENCES api_sources(id)
);

-- 接口表
CREATE TABLE IF NOT EXISTS api_endpoints (
    id INT AUTO_INCREMENT PRIMARY KEY,
    file_id INT NOT NULL,
    url VARCHAR(255) NOT NULL,
    method VARCHAR(10) NOT NULL,
    name VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (file_id) REFERENCES api_files(id),
    UNIQUE KEY unique_endpoint (url, method)
);

-- 标签表
CREATE TABLE IF NOT EXISTS api_tags (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 接口标签关联表
CREATE TABLE IF NOT EXISTS api_endpoint_tags (
    id INT AUTO_INCREMENT PRIMARY KEY,
    endpoint_id INT NOT NULL,
    tag_id INT NOT NULL,
    FOREIGN KEY (endpoint_id) REFERENCES api_endpoints(id),
    FOREIGN KEY (tag_id) REFERENCES api_tags(id),
    UNIQUE KEY unique_tagging (endpoint_id, tag_id)
);

-- 插入默认数据源
INSERT IGNORE INTO api_sources (name, description) VALUES
('code', '代码resources目录'),
('dev', 'API设计平台dev分支'),
('master', 'API设计平台master分支');

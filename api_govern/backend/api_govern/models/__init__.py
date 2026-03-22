from config.db import db

class ApiSource(db.Model):
    __tablename__ = 'api_sources'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.String(255))
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())

class ApiFile(db.Model):
    __tablename__ = 'api_files'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    source_id = db.Column(db.Integer, db.ForeignKey('api_sources.id'), nullable=False)
    file_path = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    api_source = db.relationship('ApiSource', backref=db.backref('api_files', lazy=True))

class ApiEndpoint(db.Model):
    __tablename__ = 'api_endpoints'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    file_id = db.Column(db.Integer, db.ForeignKey('api_files.id'), nullable=False)
    url = db.Column(db.String(255), nullable=False)
    method = db.Column(db.String(10), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    api_file = db.relationship('ApiFile', backref=db.backref('api_endpoints', lazy=True))
    __table_args__ = (db.UniqueConstraint('url', 'method', name='unique_endpoint'),)

class ApiTag(db.Model):
    __tablename__ = 'api_tags'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())

class ApiEndpointTag(db.Model):
    __tablename__ = 'api_endpoint_tags'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    endpoint_id = db.Column(db.Integer, db.ForeignKey('api_endpoints.id'), nullable=False)
    tag_id = db.Column(db.Integer, db.ForeignKey('api_tags.id'), nullable=False)
    __table_args__ = (db.UniqueConstraint('endpoint_id', 'tag_id', name='unique_tagging'),)

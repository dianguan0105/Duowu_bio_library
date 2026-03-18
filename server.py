#!/usr/bin/env python3
"""
度物科技文献搜索系统 - Python版后端
"""

import os
from flask import Flask, request, jsonify, send_from_directory
import glob as glob_lib
import json
from urllib.parse import unquote

app = Flask(__name__)

# 使用data文件夹
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
MD_DIR = os.path.join(DATA_DIR, 'md_enhanced')
JSON_DIR = os.path.join(DATA_DIR, 'json')

@app.route('/')
def index():
    return send_from_directory('public', 'index.html')

@app.route('/result.html')
def result():
    return send_from_directory('public', 'result.html')

@app.route('/<path:filename>')
def static_files(filename):
    if filename.startswith('api/'):
        return app.handle_request(request)
    return send_from_directory('public', filename)

@app.route('/api/search')
def search():
    keywords_param = request.args.get('keywords', '')
    keywords = [k.strip() for k in keywords_param.split(',') if k.strip()]
    logic = request.args.get('logic', 'OR').upper()
    
    if not keywords:
        return jsonify({'results': []})
    
    results = []
    
    if not os.path.isdir(MD_DIR):
        return jsonify({'error': f'MD目录不存在: {MD_DIR}'}), 500
    
    md_pattern = os.path.join(MD_DIR, '*.md')
    md_files = glob_lib.glob(md_pattern)
    
    for md_path in md_files:
        md_file = os.path.basename(md_path)
        
        # JSON匹配
        json_filename = None
        json_path = None
        
        import re
        md_match = re.search(r'(PIIS[0-9]+)', md_file, re.IGNORECASE)
        md_piis = md_match.group(1) if md_match else None
        
        if os.path.isdir(JSON_DIR):
            # 优先用PIIS编号匹配
            if md_piis:
                for json_name in os.listdir(JSON_DIR):
                    if md_piis.upper() in json_name.upper():
                        json_filename = json_name
                        json_path = os.path.join(JSON_DIR, json_name)
                        break
            
            # 如果没匹配到，尝试用作者名+期刊匹配
            if not json_filename:
                # 提取作者名（第一个单词）
                md_name = md_file.split()[0] if md_file.split() else ''
                # 提取期刊名
                md_journal = ''
                if 'cell' in md_file.lower():
                    md_journal = 'cell'
                elif 'nature' in md_file.lower():
                    md_journal = 'nature'
                elif 'science' in md_file.lower():
                    md_journal = 'science'
                
                for json_name in os.listdir(JSON_DIR):
                    json_name_lower = json_name.lower()
                    # 匹配：作者名+期刊
                    if md_name and md_journal:
                        if md_name.lower() in json_name_lower and md_journal in json_name_lower:
                            json_filename = json_name
                            json_path = os.path.join(JSON_DIR, json_name)
                            break
                    # 或者只匹配作者名
                    elif md_name and len(md_name) > 2:
                        if md_name.lower() in json_name_lower:
                            json_filename = json_name
                            json_path = os.path.join(JSON_DIR, json_name)
                            break
        
        try:
            with open(md_path, 'r', encoding='utf-8') as f:
                md_content = f.read()
            
            file_name_lower = md_file.lower()
            content_lower = md_content.lower()
            
            matched_keywords = [
                kw for kw in keywords 
                if kw.lower() in file_name_lower or kw.lower() in content_lower
            ]
            
            if logic == 'AND':
                should_include = len(matched_keywords) == len(keywords)
            else:
                should_include = len(matched_keywords) > 0
            
            if should_include:
                # 提取链接
                paper_link = ''
                lines = md_content.split('\n')
                for i, line in enumerate(lines):
                    if 'correspondence' in line.lower():
                        for j in range(i, min(i+150, len(lines))):
                            if 'https://' in lines[j] and 'doi.org' in lines[j]:
                                links = re.findall(r'<?(https://[^\s<>\]>"]+)>?', lines[j])
                                if links:
                                    paper_link = links[-1]
                                break
                        break
                
                # 提取标题
                paper_title = ''
                skip_keywords = ['graphical abstract', 'authors', 'correspondence', 'in brief', 'highlights']
                for line in md_content.split('\n'):
                    line_stripped = line.strip()
                    if line_stripped.startswith('# '):
                        title = line_stripped[2:].strip()
                        if title and not title.startswith('!'):
                            paper_title = title
                            break
                    elif line_stripped.startswith('## '):
                        title = line_stripped[3:].strip()
                        if title:
                            title_lower = title.lower()
                            if not any(kw in title_lower for kw in skip_keywords):
                                if not title.startswith('!'):
                                    paper_title = title
                                    break
                
                # JSON摘要
                json_titles_summaries = []
                if json_path and os.path.exists(json_path):
                    try:
                        with open(json_path, 'r', encoding='utf-8') as f:
                            json_data = json.load(f)
                        
                        if isinstance(json_data, list):
                            for item in json_data:
                                if isinstance(item, dict):
                                    title = item.get('title', '')
                                    summary = item.get('summary', '')
                                    if title:
                                        json_titles_summaries.append({'title': title, 'summary': summary})
                    except Exception as e:
                        print(f'读取JSON出错: {e}')
                
                results.append({
                    'mdFile': md_file,
                    'paperTitle': paper_title,
                    'mdPath': f'/api/file/md/{md_file}',
                    'jsonPath': f'/api/file/json/{json_filename}' if json_filename else '',
                    'matchedKeywords': matched_keywords,
                    'jsonTitlesSummaries': json_titles_summaries,
                    'paperLink': paper_link
                })
                
        except Exception as e:
            print(f'处理文件出错 {md_file}: {e}')
            continue
    
    return jsonify({'results': results})

@app.route('/api/file/md/<filename>')
def serve_md(filename):
    filename = unquote(filename)
    return send_from_directory(MD_DIR, filename)

@app.route('/api/file/json/<filename>')
def serve_json(filename):
    filename = unquote(filename)
    return send_from_directory(JSON_DIR, filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)

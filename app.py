from flask import Flask, request, jsonify
import uuid
from datetime import datetime

app = Flask(__name__)

advertisements = {}

@app.route('/ads', methods=['POST'])
def create_ad():
    data = request.get_json(force=True) or {}
    title = data.get('title')
    description = data.get('description')
    owner = data.get('owner')
    if not title or not description or not owner:
        return jsonify({'error': 'title, description и owner обязательны'}), 400
    ad_id = str(uuid.uuid4())
    ad = {
        'id':ad_id,
        'title': title,
        'description': description,
        'created_at': datetime.now(),
        'owner': owner}
    advertisements[ad_id] = ad
    return jsonify(ad), 201


@app.route('/ads/<ad_id>', methods=['GET'])
def get_ad(ad_id):
    ad = advertisements.get(ad_id)
    if not ad:
        return jsonify({'error': 'объявление не найдено'}), 404
    return jsonify(ad), 200


@app.route('/ads/<ad_id>', methods=['DELETE'])
def delete_ad(ad_id):
    if ad_id not in advertisements:
        return jsonify({'error': 'объявление не найдено'}), 404
    del advertisements[ad_id]
    return jsonify({'message': 'объявление удалено', 'id': ad_id}), 200


@app.route('/ads/<ad_id>', methods=['PATCH'])
def update_ad(ad_id):
    ad = advertisements.get(ad_id)
    if not ad:
        return jsonify({'error': 'объявление не найдено'}), 404
    data = request.get_json(force=True) or {}
    updated = False
    if 'title' in data:
        ad['title'] = data['title']
        updated = True
    if 'description' in data:
        ad['description'] = data['description']
        updated = True
    if updated:
        advertisements[ad_id] = ad
        return jsonify(ad), 200
    else:
        return jsonify({'message': 'нет изменений'}), 200

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
    print(advertisements)
  
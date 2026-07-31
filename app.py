from aiohttp import web
import json
from datetime import datetime

# Хранилище объявлений (в памяти)
advertisements = {}
next_id = 1

async def create_ad(request):
    global next_id
    data = await request.json()

    if 'title' not in data or 'owner' not in data:
        return web.json_response({'error': 'title and owner are required'}, status=400)

    ad = {
        'id': next_id,
        'title': data['title'],
        'description': data.get('description', ''),
        'created_at': datetime.utcnow().isoformat(),
        'owner': data['owner']
    }
    advertisements[next_id] = ad
    next_id += 1

    return web.json_response(ad, status=201)

async def get_ad(request):
    ad_id = int(request.match_info['id'])
    ad = advertisements.get(ad_id)

    if not ad:
        return web.json_response({'error': 'Not found'}, status=404)

    return web.json_response(ad)

async def delete_ad(request):
    ad_id = int(request.match_info['id'])

    if ad_id not in advertisements:
        return web.json_response({'error': 'Not found'}, status=404)

    del advertisements[ad_id]
    return web.json_response({'message': 'Deleted'}, status=200)

async def update_ad(request):
    ad_id = int(request.match_info['id'])

    if ad_id not in advertisements:
        return web.json_response({'error': 'Not found'}, status=404)

    data = await request.json()
    ad = advertisements[ad_id]

    if 'title' in data:
        ad['title'] = data['title']
    if 'description' in data:
        ad['description'] = data['description']
    if 'owner' in data:
        ad['owner'] = data['owner']

    return web.json_response(ad)

async def get_all_ads(request):
    return web.json_response(list(advertisements.values()))

app = web.Application()
app.router.add_post('/advertisements', create_ad)
app.router.add_get('/advertisements/{id}', get_ad)
app.router.add_delete('/advertisements/{id}', delete_ad)
app.router.add_put('/advertisements/{id}', update_ad)
app.router.add_get('/advertisements', get_all_ads)

if __name__ == '__main__':
    web.run_app(app, port=8080)
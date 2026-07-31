from aiohttp import web
import json
from datetime import datetime
import db

async def init_app():
    """Инициализация БД при старте"""
    await db.init_db()
    return app

async def create_ad(request):
    """POST /advertisements — создать объявление"""
    try:
        data = await request.json()
    except:
        return web.json_response({'error': 'Invalid JSON'}, status=400)

    title = data.get('title', '').strip()
    description = data.get('description', '').strip()
    owner = data.get('owner', '').strip()

    if not title:
        return web.json_response({'error': 'title is required'}, status=400)
    if not description:
        return web.json_response({'error': 'description is required'}, status=400)
    if not owner:
        return web.json_response({'error': 'owner is required'}, status=400)

    ad = await db.create_ad(title, description, owner)
    return web.json_response(ad, status=201)

async def get_ad(request):
    """GET /advertisements/{id} — получить объявление"""
    ad_id = int(request.match_info['id'])
    ad = await db.get_ad(ad_id)
    if not ad:
        return web.json_response({'error': 'Not found'}, status=404)
    return web.json_response(ad)

async def delete_ad(request):
    """DELETE /advertisements/{id} — удалить объявление"""
    ad_id = int(request.match_info['id'])
    ad = await db.get_ad(ad_id)
    if not ad:
        return web.json_response({'error': 'Not found'}, status=404)
    await db.delete_ad(ad_id)
    return web.json_response({'message': 'Deleted'}, status=200)

async def update_ad(request):
    """PUT /advertisements/{id} — обновить объявление"""
    ad_id = int(request.match_info['id'])
    ad = await db.get_ad(ad_id)
    if not ad:
        return web.json_response({'error': 'Not found'}, status=404)

    try:
        data = await request.json()
    except:
        return web.json_response({'error': 'Invalid JSON'}, status=400)

    title = data.get('title', '').strip()
    description = data.get('description', '').strip()
    owner = data.get('owner', '').strip()

    if not title:
        return web.json_response({'error': 'title is required'}, status=400)
    if not description:
        return web.json_response({'error': 'description is required'}, status=400)
    if not owner:
        return web.json_response({'error': 'owner is required'}, status=400)

    updated = await db.update_ad(ad_id, title, description, owner)
    return web.json_response(updated)

async def get_all_ads(request):
    """GET /advertisements — получить все объявления"""
    ads = await db.get_all_ads()
    return web.json_response(ads)

app = web.Application()
app.router.add_post('/advertisements', create_ad)
app.router.add_get('/advertisements/{id}', get_ad)
app.router.add_delete('/advertisements/{id}', delete_ad)
app.router.add_put('/advertisements/{id}', update_ad)
app.router.add_get('/advertisements', get_all_ads)

if __name__ == '__main__':
    import asyncio
    asyncio.run(init_app())
    web.run_app(app, port=8080)
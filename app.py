from fastapi import FastAPI
app=FastAPI(title='videocourts-org')
@app.get('/api/health')
def h(): return {'status':'ok','node':'videocourts-org'}

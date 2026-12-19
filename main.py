"""Local document review entry point. Keep the original service available separately."""
from local_app import app as local_app

if __name__ == '__main__':
    local_app.run(host='127.0.0.1', port=5056)
else:
    from fastapi import FastAPI
    from fastapi.middleware.wsgi import WSGIMiddleware

    app = FastAPI(title='Document Intelligence')

    @app.get('/health')
    def health():
        return {'status':'ok','mode':'local-retrieval'}

    app.mount('/', WSGIMiddleware(local_app))

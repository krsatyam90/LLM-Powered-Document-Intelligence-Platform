import io
from local_app import app,search,SAMPLE

def test_retrieval():
    assert search([SAMPLE],'refunds')[0][1].startswith('Refunds')
    assert not search([SAMPLE],'warranty liability')
    assert search(['Earlier version','Refunds take 10 days'],'refunds')[0][0]==2

def test_ui():
    c=app.test_client()
    assert c.get('/').status_code==200
    assert b'14 days' in c.post('/',data={'source':SAMPLE,'q':'refunds'}).data
    assert b'Unable to read' in c.post('/',data={'pdf':(io.BytesIO(b'bad'),'bad.pdf')}).data


def test_review_before_generation(monkeypatch):
    called = []
    monkeypatch.setattr('local_app.generate', lambda *args: called.append(args))
    response = app.test_client().post('/', data={
        'q': 'refunds', 'source': 'Refunds within 14 days. Refunds within 30 days.',
        'generate': 'on'})
    assert b'days (14, 30)' in response.data
    assert not called

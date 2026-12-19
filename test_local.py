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

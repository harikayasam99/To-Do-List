from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_add_task():
    client = app.test_client()
    response = client.post("/add", data={"title": "New Task"})
    assert response.status_code == 302

def test_update_status():
    client = app.test_client()
    client.post("/add", data={"title": "Status Task"})
    response = client.get("/update/1/Started")
    assert response.status_code == 302

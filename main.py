from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def read_root():
    return """
    <html>
        <head><title>Projet Simple</title></head>
        <body style='font-family: sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; background: #f0f2f5;'>
            <div style='text-align: center; background: white; padding: 2rem; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
                <h1 style='color: #0070f3;'>Application Fonctionnelle ! 🎉</h1>
                <p>Ce projet affiche une seule page et possède son Dockerfile à la racine.</p>
            </div>
        </body>
    </html>
    """
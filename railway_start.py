"""Railway web entrypoint for the Riddo Glory dashboard."""
import os
from main import create_web_app, WEB_HOST, WEB_PORT

app = create_web_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", str(WEB_PORT)))
    print(f"Starting Riddo Glory web app on {WEB_HOST}:{port}")
    import aiohttp.web
    aiohttp.web.run_app(app, host=WEB_HOST, port=port, access_log=None)

# Two-Tier App: Nginx Frontend + Python Backend

## Folder layout
```
project/
├── frontend/
│   ├── index.html     # the web page
│   ├── nginx.conf     # links frontend to backend (/api/ -> backend:5000)
│   └── Dockerfile     # multi-stage Nginx image
└── backend/
    ├── app.py         # Flask API
    ├── requirements.txt
    └── Dockerfile     # Python image
```

## How the pieces talk to each other
```
Browser ──► http://localhost:8080 ──► Nginx container (port 80)
                                        │
                                        ├── "/"     → index.html
                                        └── "/api/" → backend:5000 (Python container)
```
The browser never talks to Python directly. It only talks to Nginx, and Nginx
forwards `/api/...` requests. This avoids CORS problems and means only ONE port
needs to be open to the outside world.

## Step 1 - Build the two images
```bash
cd project/backend
docker build -t my-backend:1.0 .

cd ../frontend
docker build -t my-frontend:1.0 .

docker images      # you should see both
```

## Step 2 - Things your docker-compose.yaml must get right
1. **Name the backend service `backend`** - nginx.conf uses `http://backend:5000`.
   (Rename it? Then change `proxy_pass` in nginx.conf and rebuild the frontend.)
2. **Put both services on the same network** - Compose does this automatically
   if they are in the same file.
3. **Publish only the frontend port**, e.g. `"8080:80"`. The backend doesn't need
   a published port; Nginx reaches it over the internal network.
4. Optional: `depends_on: [backend]` on the frontend so the backend starts first.

## Step 3 - Test
- Open http://localhost:8080
- Click **Check Backend Health** → should show `OK - backend is running`
- Type a name and click **Say Hello**

## Common problems
| Symptom | Likely cause |
|---|---|
| Page loads but buttons show "cannot reach backend" | Backend service isn't named `backend`, or backend container crashed (`docker compose logs backend`) |
| 502 Bad Gateway | Nginx can't reach Python - check the backend is running and listening on `0.0.0.0:5000` |
| Frontend container exits immediately | Error in nginx.conf - check `docker logs <container>` |
| "host not found in upstream backend" | Running the frontend alone with `docker run` instead of Compose - the name `backend` only exists inside a Compose network |

## Step 4 - Update compose.yaml to use the pushed images

This lets anyone (or any machine) run your app without building anything. For Docker Hub:

yaml
services:
  frontend:
    image: YOUR_DOCKERHUB_USERNAME/my-frontend:1.0
    ports:
      - "8080:80"
    depends_on:
      - backend

  backend:
    image: YOUR_DOCKERHUB_USERNAME/my-backend:1.0

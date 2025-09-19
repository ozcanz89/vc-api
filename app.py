from fastapi import FastAPI

# Create the app object first
app = FastAPI()

# Proof route
@app.get("/hello")
async def hello():
    return {"msg": "Hello from the right file"}

# Health route
@app.get("/ping")
async def ping():
    return {"status": "ok"}

# Static OpenAPI YAML for GPT Actions
@app.get("/gpt-openapi.yaml")
async def gpt_openapi_yaml():
    return """openapi: 3.0.3
info:
  title: VC Search API (GPT Actions)
  version: 1.0.0
servers:
  - url: https://<YOUR-TUNNEL>.trycloudflare.com
paths:
  /bundle-pmid:
    post:
      summary: Bundle PMID (main + supplements, optional text)
      operationId: bundlePmid
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [pmid, root]
              properties:
                pmid: { type: string, example: "30870047" }
                root: { type: string, example: "\\\\fileshare1\\\\SciComm\\\\Reference_Library\\\\VC_references" }
      responses:
        "200":
          description: OK
          content:
            application/json:
              schema:
                type: object
                properties:
                  pmid: { type: string }
                  main: { type: object }
                  supplements: { type: array, items: { type: object } }
                  main_text: { type: object }
                  supplement_texts: { type: array, items: { type: object } }
"""

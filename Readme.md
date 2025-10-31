

## To run this:

###Via Docker

**Build** 
M1/ARM etc:
`docker build --platform linux/arm64 -t construction-rag-api .`

Otherwise:
`docker build -t construction-rag-api .`

**Run the container**
docker run -d -p 8000:8000 --name construction-rag-api construction-rag-api


### Otherwise

Install everything in requirements.txt
`pip install -r requirements.txt`

Run fastapi via uvicorn:
`python -m uvicorn app.main:app`
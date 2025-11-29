# 1) Build the Docker image

```bash
docker build -t aashour06/python:v1.0 .
```
# 2) Run a container from the image
```bash
docker container run -it aashour06/python:v1.0 python /code/python.py
```
# 3) Alternatively, pull the image from Docker Hub and run it
```bash
docker container run -it aashour06/python:v1.0 python /code/python.py
```

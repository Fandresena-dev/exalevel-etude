[![Build and Push Docker Image](https://github.com/ExaLevel/cfs-platform-api/actions/workflows/build-nightly.yml/badge.svg)](https://github.com/ExaLevel/cfs-platform-api/actions/workflows/build-nightly.yml)



python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
echo "*" > .venv/.gitignore

pip install -r requirements.txt
pip install python-lsp-server
or
pip install python-lsp-server[all]

fastapi dev main.py

deactivate
PYTHONPATH=app fastapi dev main.py --host 0.0.0.0
On ubuntu I need to
apt install python3.12-venv

PYTHONPATH=app uvicorn main:app --host 0.0.0.0 --port 8000 --reload

docker build -t cfs-platform-api .
docker tag cfs-platform-api registry.exalevel.com/cfs-africa/cfs-platform-api:preprod

docker push  registry.exalevel.com/cfs-africa/cfs-platform-api:preprod

docker run -d -p 8000:8000 --env-file=.env registry.exalevel.com/cfs-africa/cfs-platform-api:preprod

find . -type d -name "__pycache__" -exec rm -r {} +

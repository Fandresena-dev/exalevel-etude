#!/bin/bash
docker build -t cfs-platform-api .
docker tag cfs-platform-api registry.exalevel.com/cfs-africa/cfs-platform-api:preprod
docker push  registry.exalevel.com/cfs-africa/cfs-platform-api:preprod

#!/bin/bash
sleep 20
curl -X POST -H "Content-Type: application/json" \
--data @connector.json \
http://localhost:8083/connectors
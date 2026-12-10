#!/bin/bash
cd "$(dirname "$0")"

case "$1" in
    --install)  pipenv install ;;
    --createdb) bash databases/create_database.sh ;;
    --dropdb)   bash databases/drop_database.sh ;;
    --runmain)  pipenv run python src/main.py ;;
    *)          echo "Use: ./build.sh --install | --createdb | --dropdb | --runmain" ;;
esac

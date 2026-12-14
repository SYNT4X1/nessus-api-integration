from lib.nessus import Nessus
from dotenv import load_dotenv
from os import getenv

import json

load_dotenv()


ACCESS_KEY=getenv('ACCESS_KEY')
SECRET_KEY=getenv('SECRET_KEY')
HOST=getenv('NESSUS_HOST')


nessus = Nessus(
    host=HOST,
    keys=( ACCESS_KEY, SECRET_KEY )
)

if __name__ == "__main__":
    print(json.dumps(nessus.get_scans(folder_id=2), indent=2))
    print(json.dumps(nessus.get_scan_byID(6), indent=2))
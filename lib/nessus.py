import requests
import json


class Nessus:

    def __init__( self, host: str ="https://<nessus_host>", 
                  keys: tuple = ("access_key", "secret_key")):

        self.HOST = host
        self.A_KEY, self.S_KEY = keys

        self.api_headers = { 
                "X-ApiKeys" : f"accessKey={self.A_KEY}; secretKey={self.S_KEY}" 
            }
        

    def get_scans(self, **params):
        
        """
        Returns all nesssus scans via the api. Allows url path parameters to be
        passed as keyword args.
        """

        api_params = [
                      f"{param}={value}" 
                      for param, value in params.items() 
                      if value is not None
                     ]

        endpoint = f"/scans?{'&'.join(api_params)}"
        response = requests.get( 
                url=f"{self.HOST}{endpoint}",
                headers=self.api_headers,
                verify=False
            )
        return response.json()



    def get_scan_byID(self, scan_id: int = None):
        
        """
        Provided an id of a specific scan, query the api and return the 
        response body data for that specific scan
        """
        
        if scan_id is not None:
            endpoint = f"/scans/{scan_id}"
            response = requests.get( 
                url=f"{self.HOST}{endpoint}",
                headers=self.api_headers,
                verify=False
            )
            return response.json()

        else:
            raise TypeError("Missing valid scan_id...")

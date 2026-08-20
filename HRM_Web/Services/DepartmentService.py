import requests
from launchSettings import applicationUrl
class DepartmentService:
    @staticmethod
    def get_all():
        response = requests.get(f"{applicationUrl}/department")
        if response.status_code == 200:
            return response.json()
        raise Exception(response.text)
    
    @staticmethod
    def get_by_object(ObjectSearchs):
        response = requests.post(
            f"{applicationUrl}/department/get_by_object",
            json=ObjectSearchs
            )
        if response.status_code == 200:
            return response.json()
        raise Exception(response.text)
    
    
    @staticmethod
    def create(model):
        response = requests.post(
            f"{applicationUrl}/department",
            json=model
        )
        print(response.json())
        return response.json()
import requests
from launchSettings import applicationUrl
class EmployeeService:
    @staticmethod
    def get_all():
        response = requests.get(f"{applicationUrl}/employees")
        if response.status_code == 200:
            return response.json()
        raise Exception(response.text)
    
    @staticmethod
    def get_by_object(ObjectSearchs):
        response = requests.post(
            f"{applicationUrl}/employees/get_by_object",
            json=ObjectSearchs
            )
        if response.status_code == 200:
            return response.json()
        raise Exception(response.text)
    
    @staticmethod
    def search(name):
        response = requests.get(
            f"{applicationUrl}/employees",
            params={
                "name":name
            }
        )
        return response.json()
    
    @staticmethod
    def create( employee):
        response = requests.post(
            f"{applicationUrl}/employees",
            json=employee
        )
        print(response.json())
        return response.json()
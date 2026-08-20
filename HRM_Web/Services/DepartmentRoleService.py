import requests
from launchSettings import applicationUrl
class DepartmentRoleService:
    @staticmethod
    def get_all():
        response = requests.get(f"{applicationUrl}/department_role")
        if response.status_code == 200:
            return response.json()
        raise Exception(response.text)
        
    @staticmethod
    def get_by_object(ObjectSearchs):
        response = requests.post(
            f"{applicationUrl}/department_role/get_by_object",
            json=ObjectSearchs
            )
        if response.status_code == 200:
            return response.json()
        raise Exception(response.text)
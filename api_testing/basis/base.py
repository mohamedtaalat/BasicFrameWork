import requests
class Base:
    def __init__(self, url):
        self.url = url

    def getRequest(self, path):
        return requests.get(
            self.url+path
        )

    def postRequest(self, path, data):
        return requests.post(
            self.url+path
            , json=data
        )

    def putRequest(self, path, data):
        return requests.put(
            self.url+path
            , json=data
        )

    def deleteRequest(self, path):
        return requests.delete(
            self.url+path
        )

    def patchRequest(self, path, data):
        return requests.patch(
            self.url+path
            , json=data
        )


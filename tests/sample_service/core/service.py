from storage.repo import Repo

class RunService:
    def execute(self):
        return Repo().load()

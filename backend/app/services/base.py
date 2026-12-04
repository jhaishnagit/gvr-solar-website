class BaseService:
    repository = None

    def get_all(self, *conditions, **paging):
        return self.repository.get_all(*conditions, **paging)

    def get_by_id(self, key, *conditions):
        return self.repository.get_by_id(key, *conditions)

    def find_one(self, *conditions):
        return self.repository.find_one(*conditions)

    def create(self, data):
        return self.repository.create(data)

    def update_by_id(self, key, data, *conditions):
        return self.repository.update_by_id(key, data, *conditions)

    def delete_by_id(self, key, *conditions):
        return self.repository.delete_by_id(key, *conditions)

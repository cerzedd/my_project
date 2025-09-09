class Client:
    def __init__(self, client_id: int = None, driver_license: str = "", full_name: str = "",
                 passport_data: str = "", address: str = "", is_active: bool = True):
        self.client_id = client_id
        self.driver_license = driver_license
        self.full_name = full_name
        self.passport_data = passport_data
        self.address = address
        self.is_active = is_active

    def __str__(self):
        return f"Client(id={self.client_id}, name='{self.full_name}', license='{self.driver_license}')"
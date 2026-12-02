class locker:
    def __init__(self, locker_id: str, size: str):
        if not locker_id.strip() or not size.strip():
            raise ValueError("Locker ID and size cannot be empty")
        self._locker_id = locker_id
        self._size = size
        self._status = "Avaliable"
        self._pin_code : str | None = None
    @property
    def locker_id(self):
        return self._locker_id

    def is_avaliable(self):
        return self._status == "Avaliable"

    def occupy(self, pin_code: str):
        if not self.is_avaliable():
            raise ValueError("Locker is already Occupied")
        if not pin_code.strip():
            raise ValueError("pincode cannot empty")
        self._pin_code = pin_code
        self._status = "Occupied"

    def return_occupy(self, pin_code: str):
        if self.is_avaliable():
            raise ValueError("Locker is aleready empty")
        if self._pin_code != pin_code:
            raise ValueError("Incorrect pin code")
        self._pin_code = None
        self._status = "Avaliable"
class locker_bank:
    def __init__(self):
        self._locker : dict[str, locker] = {}

    def add_locker(self, locker:locker):
        if locker.locker_id in self._locker:
            raise ValueError(f"Locker {locker.locker_id} has already exits")
        self._locker[locker.locker_id] = locker

    def deposit(self, locker_id:str, pin_code:str):
        if locker_id not in self._locker:
            raise ValueError("Locker not found")
        self._locker[locker_id].occupy(pin_code)

    def pick_up(self, locker_id:str, pin_code:str):
        if locker_id not in self._locker:
            raise ValueError("Locker not found")
        self._locker[locker_id].return_occupy(pin_code)

    def avaliable_list(self):
        result: list[locker] = []
        for locker in self._locker.values():
            if locker.is_avaliable():
                result.append(locker)
        return result
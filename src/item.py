import json


class Item:  # define class Item

    # constructor
    def __init__(self, *args, serial='', name='', value=''):
        self.serial = serial
        self.name = name
        self.value = value

        if len(args) > 0:
            self.fromJson(args[0])

    # attributes
    serial: str
    name: str
    value: float

    # Item from JSON
    def fromJson(self, jsonMap):
        if not isinstance(jsonMap, dict):
            raise ValueError(
                f'Invalid item: expected a JSON object, got {type(jsonMap).__name__}'
            )
        self.serial = str(jsonMap.get('serial', ''))
        self.name = str(jsonMap.get('name', ''))
        try:
            self.value = float(jsonMap.get('value', 0))
        except (TypeError, ValueError):
            raise ValueError(
                f"Invalid item value: {jsonMap.get('value')!r} is not a number"
            )

    # Item to JSON
    def toJson(self):
        return {
            'serial': self.serial,
            'name': self.name,
            'value': self.value,
        }

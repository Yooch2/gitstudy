class ConfigManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {}
        return cls._instance

a = ConfigManager()
b = ConfigManager()

a.settings["db"] = "mysql"
print(b.settings)      # {'db': 'mysql'}
print(a is b)          # True

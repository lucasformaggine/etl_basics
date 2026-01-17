class Loader:
    def load(self, path):
        with open(path, 'r') as file:
            data = file.read()

        return data
    
    def save(self, file_name, df):
        path = f"csv/{file_name}"

        if df is not None:
            df.write_csv(path, separator=",")
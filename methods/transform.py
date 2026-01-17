import polars as pl
from methods.tags import tags

class Transformer:
    def get_row_datas(self, table):
        row_datas = []
        
        for row in table.find_all(tags["table_row"]):
            row_data = []

            for data in row.find_all(tags["table_data"]):
                row_data.append(data.text)

            if not row_data:
                continue

            row_datas.append(row_data)

        return row_datas
    
    def get_headers(self, table):
        headers = []

        for header in table.find_all(tags["table_header"]):
            headers.append(header.text)

        return headers
    
    def transform(self, table):
        row_datas = self.get_row_datas(table)
        headers = self.get_headers(table)

        data_dict = {}

        if not row_datas:
            return

        if not headers:
            return

        for idx, header in enumerate(headers):
            data_dict[header] = [row[idx] if idx < len(row) else None for row in row_datas[1:]]

        df = pl.DataFrame(data_dict)

        return df
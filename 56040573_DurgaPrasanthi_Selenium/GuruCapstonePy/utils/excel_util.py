import os
import openpyxl


def get_credentials_from_excel(relative_path, sheet_name="Sheet1"):
    base_dir = os.path.dirname(os.path.dirname(__file__))
    file_path = os.path.join(base_dir, relative_path)

    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]

    credentials = {}
    for row in sheet.iter_rows(min_row=1, max_col=2, values_only=True):
        key, value = row[0], row[1]
        if key is not None and value is not None:
            credentials[str(key).strip()] = str(value).strip()

    workbook.close()
    return credentials
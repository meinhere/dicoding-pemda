from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from sqlalchemy import create_engine

def save_to_csv(data, filename):
    """Menyimpan data ke dalam file CSV."""
    try:
        data.to_csv(filename, index=False)
        print(f"Data berhasil disimpan ke {filename}")
    except Exception as e:
        print(f"Terjadi kesalahan saat menyimpan data ke CSV: {e}")

def save_to_google_sheets(data, spreadsheet_id, range_name, credentials_file, scopes=['https://www.googleapis.com/auth/spreadsheets']):
    """Menyimpan data ke dalam Google Sheets."""
    try:
        credentials = Credentials.from_service_account_file(credentials_file, scopes=scopes)
        service = build('sheets', 'v4', credentials=credentials)
        sheet = service.spreadsheets()

        # Mengubah DataFrame menjadi list of lists untuk Google Sheets
        values = [data.columns.tolist()] + data.values.tolist()

        body = {
            'values': values
        }
        result = sheet.values().update(
            spreadsheetId=spreadsheet_id,
            range=range_name,
            valueInputOption='RAW',
            body=body
        ).execute()
        print(f"{result.get('updatedCells')} cells updated in Google Sheets.")
    except Exception as e:
        print(f"Terjadi kesalahan saat menyimpan data ke Google Sheets: {e}")

def save_to_postgresql(data, connection_string, table_name):
    """Menyimpan data ke dalam database PostgreSQL."""
    try:
        engine = create_engine(connection_string)
        data.to_sql(table_name, engine, if_exists='replace', index=False)
        print(f"Data berhasil disimpan ke tabel {table_name} di PostgreSQL")
    except Exception as e:
        print(f"Terjadi kesalahan saat menyimpan data ke PostgreSQL: {e}")

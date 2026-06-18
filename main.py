from utils.extract import scrape_fashion
from utils.transform import transform_data, transform_to_DataFrame
from utils.load import save_to_csv, save_to_google_sheets, save_to_postgresql

def main():
    """Fungsi utama untuk keseluruhan proses scraping hingga menyimpannya."""
    BASE_URL = 'https://fashion-studio.dicoding.dev/'
    all_fashions_data = scrape_fashion(BASE_URL)
    if all_fashions_data:
        DataFrame = transform_to_DataFrame(all_fashions_data)   # Mengubah variabel all_fashions menjadi DataFrame.
        DataFrame = transform_data(DataFrame, 16000)   # Mentransformasikan data
        print(DataFrame.info())

        # # Menyimpan data ke CSV
        save_to_csv(DataFrame, 'fashion_data.csv')

        # # Menyimpan data ke Google Sheets
        save_to_google_sheets(
            DataFrame,
            spreadsheet_id='1bMtQ5pNWpCcoicyrkZ-X-GDiiG00JIkoMouOaYiNim0',
            range_name='Sheet1!A1',
            credentials_file='google-sheet-api.json'
        )

        # # Menyimpan data ke PostgreSQL
        save_to_postgresql(
            DataFrame,
            connection_string='postgresql://postgres:postgres@localhost:5432/fashions',
            table_name='fashion_data'
        )
    else:
        print("Tidak ada data yang ditemukan.")


if __name__ == '__main__':
    main()

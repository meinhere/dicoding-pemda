import pandas as pd

def transform_to_DataFrame(data):
    """Mengubah data menjadi DataFrame."""
    try :
        df = pd.DataFrame(data)
        print("Data berhasil diubah menjadi DataFrame.")
        return df
    except Exception as e:
        print(f"Terjadi kesalahan saat mengubah data menjadi DataFrame: {e}")
        return None

def transform_data(data, exchange_rate):
    """Menggabungkan semua transformasi data menjadi satu fungsi."""
    try:
        # Menghapus kolom yang null
        data = data.dropna(subset=['Title', 'Price', 'Rating'])

        # Transformasi Price
        data['Price'] = data['Price'].replace('\$', '', regex=True).astype(float)
        data['Price'] = (data['Price'] * exchange_rate).astype(float)

        # Transformasi Rating
        data['Rating'] = data['Rating'].replace(r'Rating:\s*⭐\s*([0-9]+(?:\.[0-9]+)?)\s*/\s*5', r'\1', regex=True).astype(float)

        # Transformasi Colors
        data['Color'] = data['Color'].str.replace('Colors', '', regex=False).astype(int)

        # Transformasi Size
        data['Size'] = data['Size'].str.replace('Size: ', '', regex=False)

        # Transformasi Gender
        data['Gender'] = data['Gender'].str.replace('Gender: ', '', regex=False)

        return data
    except Exception as e:
        print(f"Terjadi kesalahan saat mentransformasikan data: {e}")
        return None

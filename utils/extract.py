import time

import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36"
    )
}


def fetching_content(url):
    """Mengambil konten HTML dari URL yang diberikan."""
    session = requests.Session()
    response = session.get(url, headers=HEADERS)
    try:
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException as e:
        print(f"Terjadi kesalahan ketika melakukan requests terhadap {url}: {e}")
        return None


def extract_fashion_data(product):
    """Mengambil data fashion berupa judul, harga, rating, warna, ukuran, dan jenis kelamin dari product (elemen dengan class product-detail)."""
    try:
        # Fashion Title
        fashion_title_elemen = product.find('h3').text
        fashion_title = fashion_title_elemen if fashion_title_elemen != "Unknown Product"  else None

        # Price
        price_available = product.find('span', class_='price')
        price = price_available.text if price_available else None

        # Product Details
        product_details = product.find_all('p')
        color = product_details[1].text
        size = product_details[2].text
        gender = product_details[3].text

        # Rating
        rating_elemen = product_details[0].text
        rating = rating_elemen if rating_elemen not in ["Invalid Rating / 5", "Not Rated"] else None

        fashions = {
            "Title": fashion_title,
            "Price": price,
            "Rating": rating,
            "Color": color,
            "Size": size,
            "Gender": gender,
            "Timestamp": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()) # Menambahkan timestamp untuk setiap data fashion yang diambil
        }

        return fashions
    except (AttributeError, IndexError) as e:
        print(f"Terjadi kesalahan ketika mengekstrak data fashion: {e}")
        return None


def scrape_fashion(base_url, start_page=1, delay=2):
    """Fungsi utama untuk mengambil keseluruhan data, mulai dari requests hingga menyimpannya dalam variabel data."""
    data = []
    page_number = start_page

    while True:
        url = f"{base_url}page{page_number}" if page_number > 1 else base_url
        print(f"Scraping halaman: {url}")

        try:
            content = fetching_content(url)
            if content:
                soup = BeautifulSoup(content, "html.parser")
                product_element = soup.find_all('div', class_='product-details')
                for product in product_element:
                    fashion = extract_fashion_data(product)
                    data.append(fashion)

                next_button = soup.find('li', class_='next')
                if next_button:
                    page_number += 1
                    time.sleep(delay) # Delay sebelum halaman berikutnya
                else:
                    break # Berhenti jika sudah tidak ada next button
            else:
                break # Berhenti jika ada kesalahan
        except Exception as e:
            print(f"Terjadi kesalahan selama proses scraping: {e}")

    return data

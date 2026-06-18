from unittest import TestCase
from unittest.mock import Mock, patch

import requests

from utils.extract import extract_fashion_data, fetching_content, scrape_fashion


class TestExtractFashionData(TestCase):
    @patch("utils.extract.requests.Session")
    def test_fetching_content_success(self, mock_session):
        """Test untuk memastikan fetching_content berhasil mengambil konten dengan benar."""
        mock_response = Mock()
        mock_response.content = b"<html><body>Test Content</body></html>"
        mock_response.raise_for_status.return_value = None
        mock_session.return_value.get.return_value = mock_response

        url = "https://fashion-studio.dicoding.dev/"
        result = fetching_content(url)

        self.assertEqual(result, b"<html><body>Test Content</body></html>")

    @patch("utils.extract.requests.Session")
    def test_fetching_content_request_exception(self, mock_session):
        """Test untuk memastikan fetching_content menangani exceptions dengan benar."""
        mock_response = Mock()
        mock_response.raise_for_status.side_effect = requests.exceptions.RequestException(
            "Network error"
        )
        mock_session.return_value.get.return_value = mock_response

        url = "https://fashion-studio.dicoding.dev/"
        result = fetching_content(url)

        self.assertIsNone(result)

    @patch("utils.extract.time.strftime")
    def test_extract_fashion_data_success(self, mock_time):
        """Test untuk memastikan extract_fashion_data berhasil mengekstrak data dengan benar."""
        product = Mock()
        product.find.side_effect = [Mock(text="Classic Shirt"), Mock(text="$25.00")]
        product.find_all.return_value = [
            Mock(text="Rating: ⭐ 4.5 / 5"),
            Mock(text="Colors 3"),
            Mock(text="Size: M"),
            Mock(text="Gender: Men"),
        ]
        mock_time.return_value = "2026-06-14 12:00:00"

        result = extract_fashion_data(product)

        self.assertEqual(result["Title"], "Classic Shirt")
        self.assertEqual(result["Price"], "$25.00")
        self.assertEqual(result["Rating"], "Rating: ⭐ 4.5 / 5")
        self.assertEqual(result["Color"], "Colors 3")
        self.assertEqual(result["Size"], "Size: M")
        self.assertEqual(result["Gender"], "Gender: Men")
        self.assertEqual(result["Timestamp"], "2026-06-14 12:00:00")

    @patch("utils.extract.time.strftime")
    def test_extract_fashion_data_unknown_product_title_becomes_none(self, mock_time):
        """Test untuk memastikan extract_fashion_data menangani judul produk yang tidak diketahui dengan benar."""
        product = Mock()
        product.find.side_effect = [Mock(text="Unknown Product"), Mock(text="$25.00")]
        product.find_all.return_value = [
            Mock(text="Not Rated"),
            Mock(text="Colors 3"),
            Mock(text="Size: M"),
            Mock(text="Gender: Men"),
        ]
        mock_time.return_value = "2026-06-14 12:00:00"

        result = extract_fashion_data(product)

        self.assertIsNone(result["Title"])

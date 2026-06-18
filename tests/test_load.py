from unittest import TestCase
from unittest.mock import Mock, patch
from tempfile import TemporaryDirectory
from pathlib import Path
import pandas as pd
from utils.load import save_to_csv, save_to_google_sheets, save_to_postgresql


class TestLoad(TestCase):
	def test_save_to_csv(self):
		"""Test untuk memastikan save_to_csv berhasil menyimpan DataFrame ke file CSV dengan benar."""
		data = pd.DataFrame(
			[
				{"Title": "Classic Shirt", "Price": 400000},
				{"Title": "Denim Jacket", "Price": 750000},
			]
		)

		with TemporaryDirectory() as temp_dir:
			output_file = Path(temp_dir) / "fashion.csv"

			save_to_csv(data, output_file)

			self.assertTrue(output_file.exists())
			self.assertEqual(output_file.read_text(encoding="utf-8").splitlines()[0], "Title,Price")

	@patch("utils.load.Credentials.from_service_account_file")
	def test_save_to_google_sheets_updates_values(self, mock_credentials):
		"""Test untuk memastikan save_to_google_sheets berhasil memperbarui nilai di Google Sheets dengan benar."""
		data = pd.DataFrame(
			[
				{"Title": "Classic Shirt", "Price": 400000},
				{"Title": "Denim Jacket", "Price": 750000},
			]
		)

		mock_execute = Mock(return_value={"updatedCells": 6})
		mock_update = Mock()
		mock_update.return_value.execute = mock_execute
		mock_values = Mock()
		mock_values.update = mock_update
		mock_sheet = Mock()
		mock_sheet.values.return_value = mock_values
		mock_service = Mock()
		mock_service.spreadsheets.return_value = mock_sheet

		mock_credentials.return_value = Mock()

		with patch("utils.load.build", return_value=mock_service):
			save_to_google_sheets(
				data,
				"1bMtQ5pNWpCcoicyrkZ-X-GDiiG00JIkoMouOaYiNim0",
				"Sheet1!A1",
				"google-sheet-api.json",
			)

		mock_credentials.assert_called_once_with(
			"google-sheet-api.json",
			scopes=["https://www.googleapis.com/auth/spreadsheets"],
		)
		mock_service.spreadsheets.assert_called_once()
		mock_sheet.values.assert_called_once()
		mock_update.assert_called_once()
		mock_execute.assert_called_once()

	@patch("utils.load.create_engine")
	def test_save_to_postgresql_uses_to_sql(self, mock_create_engine):
		"""Test untuk memastikan save_to_postgresql menggunakan metode to_sql dengan benar untuk menyimpan DataFrame ke PostgreSQL."""
		data = pd.DataFrame(
			[
				{"Title": "Classic Shirt", "Price": 400000},
			]
		)

		with patch.object(pd.DataFrame, "to_sql", return_value=None) as mock_to_sql:
			save_to_postgresql(data, "postgresql://postgres:postgres@localhost/db", "fashions")

		mock_create_engine.assert_called_once_with("postgresql://postgres:postgres@localhost/db")
		mock_to_sql.assert_called_once_with(
			"fashions",
			mock_create_engine.return_value,
			if_exists="replace",
			index=False,
		)

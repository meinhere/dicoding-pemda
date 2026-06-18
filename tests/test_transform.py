from unittest import TestCase
import pandas as pd
from utils.transform import transform_data, transform_to_DataFrame

class TestTransform(TestCase):
	def test_transform_to_dataframe_returns_dataframe(self):
		"""Test untuk memastikan transform_to_DataFrame mengubah data menjadi DataFrame dengan benar."""
		data = [
			{"Title": "Classic Shirt", "Price": "$25.00"},
			{"Title": "Denim Jacket", "Price": "$50.00"},
		]

		result = transform_to_DataFrame(data)

		self.assertIsInstance(result, pd.DataFrame)
		self.assertEqual(list(result["Title"]), ["Classic Shirt", "Denim Jacket"])

	def test_transform_data_cleans_and_converts_values(self):
		"""Test untuk memastikan transform_data membersihkan dan mengonversi nilai dengan benar."""
		data = pd.DataFrame(
			[
				{
					"Title": "Classic Shirt",
					"Price": "$25.00",
					"Rating": "Rating: ⭐ 4.5 / 5",
					"Color": "Colors 3",
					"Size": "Size: M",
					"Gender": "Gender: Men",
					"Timestamp": "2026-06-14 12:00:00",
				},
				{
					"Title": None,
					"Price": "$40.00",
					"Rating": "Rating: ⭐ 4.0 / 5",
					"Color": "Colors 1",
					"Size": "Size: L",
					"Gender": "Gender: Women",
					"Timestamp": "2026-06-14 12:01:00",
				},
			]
		)
		data_test = data.copy()
		result = transform_data(data_test, 16000)

		self.assertEqual(len(result), 1)
		self.assertEqual(result.loc[0, "Price"], 400000.0)
		self.assertEqual(result.loc[0, "Rating"], 4.5)
		self.assertEqual(result.loc[0, "Color"], 3)
		self.assertEqual(result.loc[0, "Size"], "M")
		self.assertEqual(result.loc[0, "Gender"], "Men")
		self.assertEqual(result.loc[0, "Timestamp"], "2026-06-14 12:00:00")

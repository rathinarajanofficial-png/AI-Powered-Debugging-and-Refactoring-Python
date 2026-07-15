import importlib.util
import os
import tempfile
import unittest


MODULE_PATH = os.path.join(os.path.dirname(__file__), "process_data.py")
spec = importlib.util.spec_from_file_location("process_data", MODULE_PATH)
process_data = importlib.util.module_from_spec(spec)
spec.loader.exec_module(process_data)


class BrokenCustomerData(dict):
    def keys(self):
        raise AttributeError("'dict' object has no attribute 'keys'")


class DataProcessorExportTests(unittest.TestCase):
    def test_export_customer_data_reproduces_the_logged_failure(self):
        processor = process_data.DataProcessor("customers.csv")
        processor.customers = {
            "C001": BrokenCustomerData({"name": "Alice", "email": "alice@example.com"})
        }

        with tempfile.NamedTemporaryFile(suffix=".csv", delete=False) as tmp:
            output_path = tmp.name

        try:
            with self.assertLogs(process_data.logger.name, level="ERROR") as captured:
                result = processor.export_customer_data(output_path, format="csv")

            self.assertFalse(result)
            self.assertIn("Error exporting data", "\n".join(captured.output))
            self.assertIn("'dict' object has no attribute 'keys'", "\n".join(captured.output))
        finally:
            if os.path.exists(output_path):
                os.remove(output_path)


if __name__ == "__main__":
    unittest.main()

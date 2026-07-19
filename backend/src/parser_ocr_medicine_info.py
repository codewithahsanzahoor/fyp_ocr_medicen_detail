import re
import os
import pandas as pd
from parser_generic import MedicalDocParser

current_directory = os.path.dirname(__file__)
previous_directory = os.path.dirname(current_directory)
csv_directory = os.path.join(previous_directory, 'resources', 'drugs_side_effects_drugs_com_new.csv')

# Ensure the CSV file exists
if not os.path.exists(csv_directory):
    raise FileNotFoundError(f"CSV file not found at path: {csv_directory}")

df = pd.read_csv(csv_directory)

class ocr_medicine_info_parser(MedicalDocParser):
    def __init__(self, text):
        super().__init__(text)

    def parse(self):
        """
        Parse the medical document and extract relevant information.

        Returns:
            dict: A dictionary containing the extracted information.
        """
        return {
            "extracted_text": self.medicine_complete("medicines_info"),
        }

    def medicine_name(self):
        medicine_pattern = re.compile(r"^[^A-Za-z]*([A-Za-z]+)\s+([\d\.]+\s*(mg|gram))", re.MULTILINE)
        refill_pattern = re.compile(r"Refill:.*(\d).*times", re.MULTILINE)
        # Extract medicines
        medicine_matches = medicine_pattern.findall(self.text)
        found_medicines = []
        if medicine_matches:
            for match in medicine_matches:
                print("Medicine found:", match)
                found_medicines.append(match)
        else:
            print("No medicines found")

        # Search for refill
        refill_match = refill_pattern.search(self.text)
        if refill_match:
            print("Refill found:", refill_match.group(1))
        else:
            print("No refill information found")

        medicine_names = [match[0] for match in medicine_matches]
        print("Medicines found:", medicine_names)

        return medicine_names

    def medicine_complete(self, which_to):
        if which_to == "medicines":
            medicine_names = self.medicine_name()
            return {"medicines": medicine_names}
        elif which_to == "medicines_info":
            medicine_names = self.medicine_name()
            medicine_details = self.get_medicine_details(medicine_names, df)
            return {"medicines_info": medicine_details}
        else:
            return "Error: which_to must be either 'medicines' or 'medicines_info'"

    def get_medicine_details(self, medicine_names, df):
        """
        Retrieve medical conditions and side effects for a list of medicine names.

        Parameters:
        - medicine_names: List of medicine names to search for.
        - df: DataFrame containing medicine data with 'brand_names', 'medical_condition', and 'side_effects' columns.

        Returns:
        - A dictionary with medicine names as keys and their details or error messages as values.
        """
        required_columns = {'brand_names', 'medical_condition', 'side_effects'}
        if not required_columns.issubset(df.columns):
            raise ValueError(f"DataFrame must contain the following columns: {required_columns}")

        result = {}
        for med_name in medicine_names:
            med_name_lower = med_name.lower()
            df_med = df[df["brand_names"].str.contains(med_name_lower, case=False, na=False)]

            if not df_med.empty:
                medical_condition = df_med.iloc[0]["medical_condition"]
                side_effects = df_med.iloc[0]["side_effects"]
                brand_names = df_med.iloc[0]["brand_names"]
                result[med_name] = {
                    "brand_names": brand_names,
                    "medical_condition": medical_condition,
                    "side_effects": side_effects,
                }
            else:
                result[med_name] = {"error": "Medicine not found in the database"}

        return result

    def get_field(self, field_name):
        pattern_dict = {
            "patient_name": {"pattern": r"Name:(.*)Date", "flags": 0},
            "patient_address": {"pattern": r"Address:(.*)\n", "flags": 0},
            "medicines": {"pattern": r"^[^A-Za-z]*([A-Za-z]+)\s+([\d\.]+\s*(mg|gram))", "flags": re.DOTALL},
            "directions": {"pattern": r"Directions:.(.*)Refill", "flags": re.DOTALL},
            "refill": {"pattern": r"Refill:.*(\d).*times", "flags": 0},
        }

        pattern_object = pattern_dict.get(field_name)
        if pattern_object:
            matches = re.findall(pattern_object["pattern"], self.text, flags=pattern_object["flags"])
            if matches:
                return matches[0].strip()

if __name__ == "__main__":
    document_text = """
    Dr John Smith, M.D
    2 Non-Important Street,
    New York, Phone (000)-111-2222

    Name: Marta Sharapova Date: 5/11/2022

    Address: 9 tennis court, new Russia, DC

    Prednisone 20 mg
    Lialda 2.4 gram

    Directions:

    Prednisone, Taper 5 mg every 3 days,
    Finish in 2.5 weeks 7
    Lialda - take 2 pill everyday for 1 month

    Refill: _2_times"""

    pp = ocr_medicine_info_parser(document_text)
    print(pp.parse())

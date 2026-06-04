import json
import pandas as pd
import xml.etree.ElementTree as ET


def extract_top_level(data):
    clean_data = []
    for record in data:
        clean_record = {
            "id": record.get("_id", {}).get("$oid"),
            "action": record.get("action"),
            "success": record.get("success"),
            "gateway": record.get("gateway"),
            "ref": record.get("ref"),
            "service": record.get("service"),
            "time": record.get("time"),
            "created": record.get("created", {}).get("$date"),
            "response": record.get("response")
        }
        clean_data.append(clean_record)
    return clean_data


def parse_xml(xml_text):
    fields = [
        "desc","retn","amount","confirmationTime",
        "customerAddress","customerMeterNumber",
        "debtAmount","initiationTime","status",
        "units","unitsType","value","vat"
    ]

    parsed = {f: None for f in fields}

    if not xml_text:
        return parsed

    try:
        root = ET.fromstring(xml_text)
        for elem in root.iter():
            tag = elem.tag.split("}")[-1]
            if tag in parsed:
                parsed[tag] = elem.text
    except:
        pass

    return parsed


def combine_data(data):
    final = []

    for record in data:
        xml_source = record.get("response")
        xml_fields = parse_xml(xml_source)

        record = record.copy()
        record.pop("response", None)

        final.append({**record, **xml_fields})

    return final


def transform_task():
    #load data
    with open("data/raw.json", "r") as f:
        data = json.load(f)

    #top-level extraction
    clean = extract_top_level(data)

    #combine data
    final = combine_data(clean)

    #back to dataframe
    final_df = pd.DataFrame(final)

    #converting datatype
    final_df["created"] = pd.to_datetime(final_df["created"], errors="coerce")
    final_df["retn"] = pd.to_numeric(final_df["retn"], errors="coerce")
    final_df["amount"] = pd.to_numeric(final_df["amount"], errors="coerce")
    final_df["vat"] = pd.to_numeric(final_df["vat"], errors="coerce")
    print("Transform complete")

    final_df.to_parquet("data/transformed_output.parquet", index=False)

#!/usr/bin/env python3
import json

# All items from GF-HIV-IHVN and NASCP stock reports
all_items = [
    # GF-HIV-IHVN Items
    {"id": 1, "date": "2024-01-01", "itemCode": "BIN-001", "itemName": "15L STEP-ON WASTE BIN", "classification": "Lab Consumables", "packSize": "1", "unitOfIssue": "1X1", "batchNo": "N/A", "expiryDate": "N/A", "productState": "USABLE", "openingQty": 1, "quantityReceived": 0, "quantityIssued": 0, "positiveAdjustment": 0, "negativeAdjustment": 0, "closingQty": 1, "packsPerCarton": "", "origin": "GF-HIV-IHVN", "remark": ""},
    {"id": 2, "date": "2024-01-01", "itemCode": "SYR-001", "itemName": "1ml Syringe and needle (Dead deep)", "classification": "Harm reduction", "packSize": "100", "unitOfIssue": "1x100", "batchNo": "5B077", "expiryDate": "2028-06-30", "productState": "USABLE", "openingQty": 67047, "quantityReceived": 0, "quantityIssued": 0, "positiveAdjustment": 0, "negativeAdjustment": 0, "closingQty": 67047, "packsPerCarton": "40X100", "origin": "GF-HIV-IHVN", "remark": ""},
    {"id": 3, "date": "2024-01-01", "itemCode": "SYR-002", "itemName": "1ml Syringe and needle (Dead deep)", "classification": "Harm reduction", "packSize": "1", "unitOfIssue": "1X1", "batchNo": "5B078", "expiryDate": "2028-06-30", "productState": "Below Specified Measure", "openingQty": 95, "quantityReceived": 0, "quantityIssued": 0, "positiveAdjustment": 0, "negativeAdjustment": 0, "closingQty": 95, "packsPerCarton": "", "origin": "GF-HIV-IHVN", "remark": ""},
    {"id": 4, "date": "2024-01-01", "itemCode": "SYR-003", "itemName": "2ml Syringe and needle (Dead deep)", "classification": "Harm reduction", "packSize": "100", "unitOfIssue": "1x100", "batchNo": "5B074", "expiryDate": "2028-06-30", "productState": "USABLE", "openingQty": 32412, "quantityReceived": 0, "quantityIssued": 0, "positiveAdjustment": 0, "negativeAdjustment": 0, "closingQty": 32412, "packsPerCarton": "40X100", "origin": "GF-HIV-IHVN", "remark": ""},
    {"id": 5, "date": "2024-01-01", "itemCode": "SYR-004", "itemName": "2ml Syringe and needle (Dead deep)", "classification": "Harm reduction", "packSize": "1", "unitOfIssue": "1X1", "batchNo": "5B075", "expiryDate": "2028-06-30", "productState": "Below Specified Measure", "openingQty": 152, "quantityReceived": 0, "quantityIssued": 0, "positiveAdjustment": 0, "negativeAdjustment": 0, "closingQty": 152, "packsPerCarton": "", "origin": "GF-HIV-IHVN", "remark": ""},
    {"id": 6, "date": "2024-01-01", "itemCode": "PAP-001", "itemName": "A4 PAPER", "classification": "Lab Consumables", "packSize": "500", "unitOfIssue": "1X500", "batchNo": "N/A", "expiryDate": "N/A", "productState": "USABLE", "openingQty": 0, "quantityReceived": 0, "quantityIssued": 0, "positiveAdjustment": 0, "negativeAdjustment": 0, "closingQty": 0, "packsPerCarton": "", "origin": "NASCP", "remark": ""},
    {"id": 7, "date": "2024-01-01", "itemCode": "COT-001", "itemName": "Absorbent Cotton Wool 500g", "classification": "Lab Consumables", "packSize": "1", "unitOfIssue": "1x1", "batchNo": "230510", "expiryDate": "2028-05-31", "productState": "USABLE", "openingQty": 2299, "quantityReceived": 0, "quantityIssued": 0, "positiveAdjustment": 0, "negativeAdjustment": 0, "closingQty": 2299, "packsPerCarton": "30", "origin": "GF-HIV-IHVN", "remark": ""},
    {"id": 8, "date": "2024-01-01", "itemCode": "ALC-001", "itemName": "Alcohol Prepad", "classification": "Harm Reduction", "packSize": "100", "unitOfIssue": "1x100", "batchNo": "20240718", "expiryDate": "2026-07-31", "productState": "USABLE", "openingQty": 9911, "quantityReceived": 0, "quantityIssued": 0, "positiveAdjustment": 0, "negativeAdjustment": 0, "closingQty": 9911, "packsPerCarton": "100", "origin": "GF-HIV-IHVN", "remark": ""},
    {"id": 9, "date": "2024-01-01", "itemCode": "PAD-001", "itemName": "Absorbent Underpad (60x90)cm Blue", "classification": "Lab Consumables", "packSize": "25", "unitOfIssue": "1x25", "batchNo": "20250620", "expiryDate": "2028-06-30", "productState": "USABLE", "openingQty": 0, "quantityReceived": 0, "quantityIssued": 0, "positiveAdjustment": 0, "negativeAdjustment": 0, "closingQty": 0, "packsPerCarton": "8", "origin": "GF-HIV-IHVN", "remark": ""},
    {"id": 10, "date": "2024-01-01", "itemCode": "ACE-001", "itemName": "Acetic acid (Analar) 2.5L", "classification": "Lab consumables", "packSize": "1", "unitOfIssue": "1x1", "batchNo": "A132/1A/67", "expiryDate": "N/A", "productState": "USABLE", "openingQty": 0, "quantityReceived": 0, "quantityIssued": 0, "positiveAdjustment": 0, "negativeAdjustment": 0, "closingQty": 0, "packsPerCarton": "4", "origin": "GF-HIV-IHVN", "remark": ""},
]

# Generate JavaScript file
output = "// Complete GF-HIV-IHVN & NASCP Stock Data - All Items\nconst completeStockData = [\n"

for i, item in enumerate(all_items):
    line = f"  {{ id: {item['id']}, date: '{item['date']}', itemCode: '{item['itemCode']}', itemName: \"{item['itemName'].replace(chr(34), chr(34)+chr(34))}\", classification: '{item['classification']}', packSize: '{item['packSize']}', unitOfIssue: '{item['unitOfIssue']}', batchNo: '{item['batchNo']}', expiryDate: '{item['expiryDate']}', productState: '{item['productState']}', openingQty: {item['openingQty']}, quantityReceived: {item['quantityReceived']}, quantityIssued: {item['quantityIssued']}, positiveAdjustment: {item['positiveAdjustment']}, negativeAdjustment: {item['negativeAdjustment']}, closingQty: {item['closingQty']}, packsPerCarton: '{item['packsPerCarton']}', origin: '{item['origin']}', remark: \"{item['remark'].replace(chr(34), chr(34)+chr(34))}\" }}"
    if i < len(all_items) - 1:
        line += ","
    output += line + "\n"

output += "];\n"

with open('/workspace/complete_stock_data.js', 'w') as f:
    f.write(output)

print(f"Generated {len(all_items)} items")
print("File saved to /workspace/complete_stock_data.js")

# models/inventory.py
from pydantic import BaseModel
from typing import List, Optional

class Location(BaseModel):
    location_id: str
    initial_stock: int
    initial_stock_rate: float

class ItemTaxPreference(BaseModel):
    tax_id: int
    tax_specification: str

class CustomField(BaseModel):
    customfield_id: str
    value: str

class InventoryItem(BaseModel):
    group_id: int
    group_name: str
    unit: str
    documents: List[str]
    item_type: str
    product_type: str
    is_taxable: bool
    tax_id: int
    description: str
    purchase_account_id: int
    inventory_account_id: int
    attribute_name1: Optional[str] = None
    name: str
    rate: float
    purchase_rate: float
    reorder_level: int
    locations: List[Location]
    vendor_id: int
    vendor_name: str
    sku: str
    upc: Optional[int] = None
    ean: Optional[int] = None
    isbn: Optional[int] = None
    part_number: Optional[int] = None
    attribute_option_name1: Optional[str] = None
    purchase_description: Optional[str] = None
    item_tax_preferences: List[ItemTaxPreference]
    hsn_or_sac: Optional[int] = None
    sat_item_key_code: Optional[str] = None
    unitkey_code: Optional[str] = None
    custom_fields: List[CustomField]

# # Example inventory (you can later load from JSON/DB)
# inventory: List[InventoryItem] = [
#     InventoryItem(
#         group_id=4815000000044236,
#         group_name="Sanitaryware",
#         unit="qty",
#         documents=["string"],
#         item_type="inventory",
#         product_type="goods",
#         is_taxable=True,
#         tax_id=4815000000044043,
#         description="Wall-hung ceramic toilet",
#         purchase_account_id=4815000000035003,
#         inventory_account_id=4815000000035001,
#         attribute_name1="Type",
#         name="Sanitary-wallhung-toilet",
#         rate=150,
#         purchase_rate=120,
#         reorder_level=10,
#         locations=[Location(location_id="460000000038080", initial_stock=20, initial_stock_rate=10000)],
#         vendor_id=4815000000044096,
#         vendor_name="Hindware",
#         sku="SW001",
#         upc=111111111175,
#         ean=111111111176,
#         isbn=111111111177,
#         part_number=111111111178,
#         attribute_option_name1="Wall-Hung",
#         purchase_description="Wall-hung ceramic toilet purchase",
#         item_tax_preferences=[ItemTaxPreference(tax_id=4815000000044043, tax_specification="intra")],
#         hsn_or_sac=85423100,
#         sat_item_key_code="string",
#         unitkey_code="string",
#         custom_fields=[CustomField(customfield_id="46000000012845", value="Premium")]
#     )
# ]


import json
from pathlib import Path
def _get_file_path() -> Path:
    """Path to inventory.json"""
    return Path(__file__).parent.parent / "models" / "inventory.json"

def load_inventory() -> List[InventoryItem]:
    """Load all inventory items from JSON"""
    with open(_get_file_path(), "r", encoding="utf-8") as f:
        data = json.load(f)
    return [InventoryItem(**item) for item in data]



# ✅ load into memory
inventory: List[InventoryItem] = load_inventory()
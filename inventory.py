"""In-memory product inventory with JSON persistence."""

import json
from dataclasses import dataclass, replace
from decimal import Decimal, InvalidOperation
from pathlib import Path


def _text(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a nonempty string")
    return value.strip()


def _quantity(value, field, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f"{field} must be an integer >= {minimum}")
    return value


def _price(value):
    if isinstance(value, bool) or not isinstance(value, (str, int, float, Decimal)):
        raise ValueError("price must be a finite nonnegative number")
    try:
        price = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("price must be a finite nonnegative number") from exc
    if not price.is_finite() or price < 0:
        raise ValueError("price must be a finite nonnegative number")
    return price


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: Decimal
    stock: int


class Inventory:
    """Identify products by case-sensitive SKUs, with surrounding spaces ignored."""

    def __init__(self):
        self._products = {}

    def register_product(self, sku, name, price, stock=0):
        """Register a product and return it. Raise ValueError for duplicate SKUs."""
        sku = _text(sku, "sku")
        if sku in self._products:
            raise ValueError(f"Duplicate SKU: {sku}")
        product = Product(sku, _text(name, "name"), _price(price), _quantity(stock, "stock"))
        self._products[sku] = product
        return product

    def get_product(self, sku):
        """Look up a SKU. Raise KeyError if it is unknown."""
        return self._products[_text(sku, "sku")]

    def remove_product(self, sku):
        """Remove and return a product. Raise KeyError for an unknown SKU."""
        return self._products.pop(_text(sku, "sku"))

    def update_stock(self, sku, stock):
        """Set the absolute stock quantity and return the updated product."""
        product = self.get_product(sku)
        updated = replace(product, stock=_quantity(stock, "stock"))
        self._products[product.sku] = updated
        return updated

    def search_products(self, query):
        """Return case-insensitive substring matches by SKU or name."""
        query = _text(query, "query").casefold()
        return [
            product for product in self._products.values()
            if query in product.sku.casefold() or query in product.name.casefold()
        ]

    def is_available(self, sku, quantity=1):
        """Return whether the SKU exists and has at least the requested quantity."""
        quantity = _quantity(quantity, "quantity", minimum=1)
        product = self._products.get(_text(sku, "sku"))
        return product is not None and product.stock >= quantity

    def total_value(self):
        """Return the sum of unit price times stock as a Decimal."""
        return sum(
            (product.price * product.stock for product in self._products.values()),
            Decimal(0),
        )

    def low_stock_alerts(self, threshold=5):
        """Return products with stock at or below the threshold."""
        threshold = _quantity(threshold, "threshold")
        return [product for product in self._products.values() if product.stock <= threshold]

    def export_json(self, path):
        """Write a UTF-8 JSON array, storing unit prices as decimal strings."""
        records = [
            {"sku": p.sku, "name": p.name, "price": str(p.price), "stock": p.stock}
            for p in self._products.values()
        ]
        Path(path).write_text(
            json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    def import_json(self, path):
        """Replace the inventory only after validating every record."""
        records = json.loads(Path(path).read_text(encoding="utf-8"), parse_float=Decimal)
        if not isinstance(records, list):
            raise ValueError("Inventory JSON must contain an array of products")
        imported = Inventory()
        for index, record in enumerate(records):
            if not isinstance(record, dict) or record.keys() != {"sku", "name", "price", "stock"}:
                raise ValueError(f"Invalid product fields at index {index}")
            try:
                imported.register_product(**record)
            except ValueError as exc:
                raise ValueError(f"Invalid product at index {index}: {exc}") from exc
        self._products = imported._products

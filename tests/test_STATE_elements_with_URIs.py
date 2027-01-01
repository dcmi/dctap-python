"""
Tests TAPStatementTemplate._warn_if_value_not_urilike
- Values of following properties should (or could) be 'IRI-like':
  - propertyID
  - valueDataType
- If found not to be IRI-like, records warning in sc.state_warns.

Does not test:
- valueConstraint (when valueConstraintType is 'IRIstem')
"""

import pytest
from dctap.tapclasses import TAPStatementTemplate, TAPShape

def test_warn_if_propertyID_not_URI():
    """Values of propertyID should be IRI-like."""
    sc = TAPStatementTemplate()
    sc.propertyID = "P31"
    sc._warn_if_value_not_urilike()
    assert len(dict(sc.state_warns)) == 1
    warning = "Value 'P31' does not look like a URI."
    assert sc.state_warns["propertyID"] == warning

def test_warn_if_valueDataType_not_URI():
    """Values of valueDataType should be IRI-like."""
    sc = TAPStatementTemplate()
    sc.propertyID = "wdt:P31"
    sc.valueDataType = "date"
    sc._warn_if_value_not_urilike()
    assert len(dict(sc.state_warns)) == 1
    assert sc.state_warns["valueDataType"] == "Value 'date' does not look like a URI."


@pytest.mark.parametrize(
    "shape_id",
    ["Scholarly Resource", "FoodShape", "https://example.org/shape", ""],
)
def test_shape_id_need_not_be_a_uri(shape_id):
    """Both explicit and default shape identifiers can be plain text."""
    shape = TAPShape(shapeID=shape_id).normalize({})

    assert shape.shapeID == (shape_id or "default")
    assert shape.get_warnings() == {}

# superagi/controllers/budget.py - Documentation

## File Metadata
- **Path**: `superagi/controllers/budget.py`
- **Type**: .py
- **Size**: 2,155 bytes
- **Lines**: 98
- **Words**: ~187
- **Last Modified**: See git history

---

## Original Source Code

```python
from fastapi import APIRouter
from fastapi import HTTPException, Depends
from fastapi_jwt_auth import AuthJWT
from fastapi_sqlalchemy import db
from pydantic import BaseModel

from superagi.helper.auth import check_auth
from superagi.models.budget import Budget
# from superagi.types.db import BudgetIn, BudgetOut

router = APIRouter()


class BudgetOut(BaseModel):
    id: int
    budget: float
    cycle: str

    class Config:
        orm_mode = True


class BudgetIn(BaseModel):
    budget: float
    cycle: str

    class Config:
        orm_mode = True

@router.post("/add", response_model=BudgetOut, status_code=201)
def create_budget(budget: BudgetIn,
                  Authorize: AuthJWT = Depends(check_auth)):
    """
    Create a new budget.

    Args:
        budget: Budget details.

    Returns:
        Budget: Created budget.

    """

    new_budget = Budget(
        budget=budget.budget,
        cycle=budget.cycle
    )
    db.session.add(new_budget)
    db.session.commit()

    return new_budget


@router.get("/get/{budget_id}", response_model=BudgetOut)
def get_budget(budget_id: int,
               Authorize: AuthJWT = Depends(check_auth)):
    """
    Get a budget by budget_id.

    Args:
        budget_id: Budget ID.

    Returns:
        Budget: Retrieved budget.

    """

    db_budget = db.session.query(Budget).filter(Budget.id == budget_id).first()
    if not db_budget:
        raise HTTPException(status_code=404, detail="budget not found")
    return db_budget


@router.put("/update/{budget_id}", response_model=BudgetOut)
def update_budget(budget_id: int, budget: BudgetIn,
                  Authorize: AuthJWT = Depends(check_auth)):
    """
    Update budget details by budget_id.

    Args:
        budget_id: Budget ID.
        budget: Updated budget details.

    Returns:
        Budget: Updated budget.

    """

    db_budget = db.session.query(Budget).filter(Budget.id == budget_id).first()
    if not db_budget:
        raise HTTPException(status_code=404, detail="budget not found")

    db_budget.budget = budget.budget
    db_budget.cycle = budget.cycle
    db.session.commit()

    return db_budget

```

---

## High-Level Overview

This Python module is part of the SuperAGI system. It contains:
- **4** class(es)
- **3** function(s)
- **8** import statement(s)
- **0** constant(s)

---

## Detailed Walkthrough

### Imports and Dependencies

- `from fastapi import APIRouter`
- `from fastapi import HTTPException, Depends`
- `from fastapi_jwt_auth import AuthJWT`
- `from fastapi_sqlalchemy import db`
- `from pydantic import BaseModel`
- `from superagi.helper.auth import check_auth`
- `from superagi.models.budget import Budget`
- `from superagi.types.db import BudgetIn, BudgetOut`

### Classes

#### `BudgetOut` (line 14)

No docstring

#### `Config` (line 19)

No docstring

#### `BudgetIn` (line 23)

No docstring

#### `Config` (line 27)

No docstring

### Functions

#### `create_budget(budget: BudgetIn,
                  Authorize: AuthJWT = Depends(check_auth)` (line 31)

Create a new budget.

    Args:
        budget: Budget details.

    Returns:
        Budget: Created budget.

#### `get_budget(budget_id: int,
               Authorize: AuthJWT = Depends(check_auth)` (line 55)

Get a budget by budget_id.

    Args:
        budget_id: Budget ID.

    Returns:
        Budget: Retrieved budget.

#### `update_budget(budget_id: int, budget: BudgetIn,
                  Authorize: AuthJWT = Depends(check_auth)` (line 75)

Update budget details by budget_id.

    Args:
        budget_id: Budget ID.
        budget: Updated budget details.

    Returns:
        Budget: Updated budget.

---

## Usage Examples

To use this module in your code:

```python
# Import the module
from superagi.controllers.budget import ClassName, function_name

# Use the imported components
# (See class and function documentation above)
```

---

## Performance & Security Notes

⚠️ Performs SQL operations - ensure parameterized queries to prevent SQL injection.

---

## Related Files

- [superagi/helper/auth.py](../superagi_helper_auth.py_docs.md)
- [superagi/models/budget.py](../superagi_models_budget.py_docs.md)

---

## Tests & Verification

No dedicated test file identified. Consider adding tests for this module.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.515794Z

---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_ANY_PROPELLER_BROKEN

```c
// 0x8753EB13DE77F4FC
BOOL _IS_ANY_PROPELLER_BROKEN(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88820",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "plane only, 143827f50 walks part array +0x30/+0x38 with the same any-broken test; part sweep in smugglerrecoverplane; the part word is a guess | third blind reading agrees: _IS_ANY_PROPELLER_BROKEN"
}
```

---
ns: SCRIPT
aliases: ["_TRY_REGISTER_SCRIPT_DATA_ENTITY"]
confidence: rage.tools estimate low
---
## _TRY_GET_SCRIPT_COMPONENT_OF_TYPE

```c
// 0xECBFED88A18A9D7F
BOOL _TRY_GET_SCRIPT_COMPONENT_OF_TYPE(Any p0, Any p1, int p2, Entity p3, Any p4, Any* p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03CD9870",
 "calls": 62,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "SCRIPT::_TRY_GET_SCRIPT_COMPONENT_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "7 cells -> bool: validates a pool handle (0x143cdb9f0), resolves a typeof() type handle (0x143cdba00), checks its bit in the handle's type mask, then 0x143cdba50 writes the result; scripts pass typeof(T) and a key hash and bail on false."
}
```

---
ns: VEHICLE
aliases: ["GET_VEHICLE_IS_DUMMY", "_VEHICLE_ITEM_EXISTS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _VEHICLE_IS_VALID_MODEL_HASH

```c
// 0x34EC359184E16AE4
BOOL _VEHICLE_IS_VALID_MODEL_HASH(Hash p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A96E20",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Binary-searches a sorted table by 64-bit key, returns a flag byte of the record, then validates the key in a hashed registry. Meaning of table unknown; name is a guess forced by sort window. | third blind reading agrees: _VEHICLE_IS_VALID_MODEL",
 "scripthook_vi_guess": "GET_VEHICLE_IS_DUMMY",
 "scripthook_vi_confidence": "inferred-medium"
}
```

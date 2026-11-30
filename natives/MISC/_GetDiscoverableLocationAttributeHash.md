---
ns: MISC
aliases: ["_GET_DISCOVERABLE_STRING_HASH"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_DISCOVERABLE_LOCATION_ATTRIBUTE_HASH

```c
// 0xD4D69ABE605E6C2A
Hash _GET_DISCOVERABLE_LOCATION_ATTRIBUTE_HASH(int location, Hash attribute);
```

## Parameters
* **location**:
* **attribute**:

## Return value

## Research
```json
{
 "rva": "0x03CD1900",
 "calls": 79,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Location record (142f04fe0) -> definition +0x20 -> first hash table, value for the key; 79 calls read Hash(\"subtype\") and compare with Hash(\"convenience\"), Hash(\"gym\"). | adjudicated (B)"
}
```

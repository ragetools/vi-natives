---
ns: MISC
aliases: ["_GET_DISCOVERABLE_STAT"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_DISCOVERABLE_LOCATION_ATTRIBUTE_AS_INT

```c
// 0x583F7E82D7AEF40D
int _GET_DISCOVERABLE_LOCATION_ATTRIBUTE_AS_INT(int location, Hash attribute);
```

## Parameters
* **location**:
* **attribute**:

## Return value

## Research
```json
{
 "rva": "0x03CD18A0",
 "calls": 37,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Location record (142f04fe0) -> definition +0x20 -> second (int) hash table, value for the key, 0 if absent; scripts read Hash(\"Discovered\"), Hash(\"MinSpeed\") and 0x791A6484 and test or format the number. | adjudicated (B)"
}
```

---
ns: MISC
aliases: ["POI_GET_TYPE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TRY_GET_LOCATION_TYPE_DATA

```c
// 0x0CF51CD7FE7BFD8A
BOOL _TRY_GET_LOCATION_TYPE_DATA(Hash typeHash, Any* outData);
```

## Parameters
* **typeHash**:
* **outData**:

## Return value

## Research
```json
{
 "rva": "0x03E92D30",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "142B1B4E0 finds the record in the active location manager's +0x20 table and copies its +4 dword and +8 qword out; scripts pass literal type hashes (0x1458B7E2, 0x4A49FFAF) from a list. | third blind reading agrees: _TRY_GET_LOCATION_ZONE_DATA"
}
```

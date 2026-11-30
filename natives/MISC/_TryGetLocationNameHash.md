---
ns: MISC
aliases: ["_TRY_GET_POI_NAME_HASH"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TRY_GET_LOCATION_NAME_HASH

```c
// 0x3D6802361C5BBB26
BOOL _TRY_GET_LOCATION_NAME_HASH(int locationId, Hash* outHash);
```

## Parameters
* **locationId**:
* **outHash**:

## Return value

## Research
```json
{
 "rva": "0x03E92CD0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "142B19AB0 finds the record in the active location manager (+0x30 table) and writes the dword at record+4; scripts iterate location ids and store (id, hash) pairs. | third blind reading agrees: _TRY_GET_LOCATION_TYPE_HASH"
}
```

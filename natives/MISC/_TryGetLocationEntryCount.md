---
ns: MISC
aliases: ["_TRY_GET_POI_GPS_ID"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TRY_GET_LOCATION_ENTRY_COUNT

```c
// 0x5EFC49F088F38578
BOOL _TRY_GET_LOCATION_ENTRY_COUNT(Hash locationId, int* outCount);
```

## Parameters
* **locationId**:
* **outCount**:

## Return value

## Research
```json
{
 "rva": "0x03E92C10",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Looks the id up in the active set's +0x30 table and writes an int from 142B162E0 of the entry, true when nonzero; scripts call it after _GET_HASH_OF_LOCATION_TYPE and treat <= 0 as failure. A's GPS noun is unsupported. | third blind reading agrees: _TRY_GET_LOCATION_INSTANCE_COUNT"
}
```

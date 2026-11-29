---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SCRIPT_AREA_LINKED_MAP_STATE

```c
// 0x0F7C0675598327EC
unsigned int _GET_SCRIPT_AREA_LINKED_MAP_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C198E0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_SCRIPT_AREA_LINKED_MAP_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int key) -> 143c1ee40: value from map DAT_14ab7ebb0 (next to the map-state tables), 0 if absent; story000 issues _ADD_MAP_STATE_REQUEST(0x6EBAE436, key, \"enabled\", 2, ...) only when it is non-zero; bracket _GET_SCRIPT_AREA_FROM_NAME_HASH < x < B2F5 < _GET_SCRIPT_AREA_NAME_HASH"
}
```

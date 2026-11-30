---
ns: MISC
aliases: ["_GET_SCRIPT_AREA_LINKED_MAP_STATE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_SCRIPT_AREA_LINKED_TO_MAP_STATE

```c
// 0x0F7C0675598327EC
int _GET_SCRIPT_AREA_LINKED_TO_MAP_STATE(int mapState);
```

## Parameters
* **mapState**:

## Return value

## Research
```json
{
 "rva": "0x03C198E0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Looks the key up in a table beside the map-state tables, returns a script area id or 0; callers feed it to _CLEAR_SCRIPT_AREA_OF_ENTITIES/_GET_BOUNDING_RADIUS_OF_SCRIPT_AREA and add map-state requests for the key.",
 "estimate": "MISC::_GET_SCRIPT_AREA_LINKED_MAP_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int key) -> 143c1ee40: value from map DAT_14ab7ebb0 (next to the map-state tables), 0 if absent; story000 issues _ADD_MAP_STATE_REQUEST(0x6EBAE436, key, \"enabled\", 2, ...) only when it is non-zero; bracket _GET_SCRIPT_AREA_FROM_NAME_HASH < x < B2F5 < _GET_SCRIPT_AREA_NAME_HASH"
}
```

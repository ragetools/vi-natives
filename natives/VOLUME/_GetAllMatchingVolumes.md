---
ns: VOLUME
confidence: rage.tools exe-ghidra-medium
---
## _GET_ALL_MATCHING_VOLUMES

```c
// 0x4F7A7C3A9D5F296E
BOOL _GET_ALL_MATCHING_VOLUMES(Any* query, Any* outVolumes);
```

## Parameters
* **query**:
* **outVolumes**:

## Return value

## Research
```json
{
 "rva": "0x04A81AE0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "145b22430 builds a volume query from the script struct (coords, radius, flags 4096, tag array) with the builder _DOES_VOLUME_WITH_ARGS_EXIST uses, and collects matches into the out array via 145b224c0; scripts skip a spawn point when it returns true.",
 "estimate": "VOLUME::_GET_ALL_MATCHING_VOLUMES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&query, &out) -> bool: 145b22430 builds the volume query from the script struct with 141d5b2d0 (as 0x5E4F) and collects through 145b224c0; scripts skip a spawn point when it returns true for type 0xDA01A7DE within 20 to 100 m; whether out is one volume or an array is unread"
}
```

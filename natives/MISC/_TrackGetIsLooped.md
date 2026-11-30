---
ns: MISC
aliases: ["_TRACK_ROUTE_IS_LOOPED"]
confidence: rage.tools exe-ghidra-medium
---
## _TRACK_GET_IS_LOOPED

```c
// 0xC678A20EF67E4205
BOOL _TRACK_GET_IS_LOOPED(int track);
```

## Parameters
* **track**:

## Return value

## Research
```json
{
 "rva": "0x04A96090",
 "calls": 44,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Finds the track record in the map _TRACK_GET_NUM_ROUTES uses and returns byte +0x50; the racing script wraps a negative checkpoint index to the end only when it is true.",
 "estimate": "VEHICLE::_TRACK_ROUTE_IS_LOOPED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (route hash) -> bool: FUN_142e10ef0 finds the record in map DAT_14a4b9c58/60 (FUN_142e0fcf0) and returns byte +0x50; siblings over the same map are 0xCF75, 0x8C17, 0xEC73, 0x8C3B (next handlers) and 0x48218A70BA2B8590 (has-route-loaded, H bracket); a script resets an index to 0 when it is false; noun and meaning guessed"
}
```

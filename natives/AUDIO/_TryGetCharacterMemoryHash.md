---
ns: AUDIO
confidence: rage.tools estimate low
---
## _TRY_GET_CHARACTER_MEMORY_HASH

```c
// 0x9BD692EF6B654CDC
BOOL _TRY_GET_CHARACTER_MEMORY_HASH(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BFA430",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_TRY_GET_CHARACTER_MEMORY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar hash, key hash, &out) -> bool: thunk 142f738a0 = 142f736a0(a,b,type 1) on the two-level map DAT_147efe980/988 that wave-3 BA3C _TRY_GET_CHARACTER_MEMORY_BOOL reads with type 0 (142f73650); copies a 4-byte value to *out and returns found; callers pass E14D40F7(perschar of PLAYER_PED_ID) with keys 0x4837850A/0x476A2742 and compare out with Hash-typed locals; type-2 sibling "
}
```

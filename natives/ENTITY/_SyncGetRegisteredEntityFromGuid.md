---
ns: ENTITY
aliases: ["_SYNC_IS_ENTITY_READY"]
confidence: rage.tools exe-ghidra-medium
---
## _SYNC_GET_REGISTERED_ENTITY_FROM_GUID

```c
// 0x6E175F50E7EE34E6
BOOL _SYNC_GET_REGISTERED_ENTITY_FROM_GUID(Any* guid, Any* outEntity);
```

## Parameters
* **guid**:
* **outEntity**:

## Return value

## Research
```json
{
 "rva": "0x04465800",
 "calls": 46,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "14101c3a0: hashes a 16-byte key, looks it up in registry 147bd7930 and writes an entity ref. Scripts build a System.Guid, call this, then DOES_ENTITY_EXIST on the out. Entity-from-GUID lookup; prefix only for order.",
 "estimate": "SCRIPT::_SYNC_IS_ENTITY_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&16-byte handle, &out) -> 14101c3a0 (not decompiled) returns bool; scripts call it on structs (&local, &p0->f_2B0); placeholder"
}
```

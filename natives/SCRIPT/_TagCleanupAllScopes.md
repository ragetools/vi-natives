---
ns: SCRIPT
aliases: ["_TAG_CLEANUP_ALL_FOR_SCRIPT"]
confidence: rage.tools exe-ghidra-medium
---
## _TAG_CLEANUP_ALL_SCOPES

```c
// 0xE90EF8B5663D5759
void _TAG_CLEANUP_ALL_SCOPES(BOOL force);
```

## Parameters
* **force**:

## Research
```json
{
 "rva": "0x04465DE0",
 "calls": 31,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "141b6c3a0 -> 141bf4ff0(mgr, script record, b): releases the record callbacks, zeroes its count, walks all entries. Scripts call it at shutdown (p1 == 2) right before _TAG_UNREGISTER_SCOPE_LOADED/SPAWNED_CALLBACK.",
 "estimate": "SCRIPT::_TAG_CLEANUP_ALL_FOR_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> 141b6c3a0 -> 141bf4ff0(mgr, script record, b): releases the record callbacks (+0x20, +0x2c), zeroes count +0x18, sets +0x8=1, walks its entries; scripts call (p1 == 2) in shutdown paths; sorts before _TAG_CLEANUP_SCOPE_*"
}
```

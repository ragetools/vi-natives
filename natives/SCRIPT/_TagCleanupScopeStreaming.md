---
ns: SCRIPT
confidence: rage.tools exe-ghidra-medium
---
## _TAG_CLEANUP_SCOPE_STREAMING

```c
// 0xD5CD19991353BE92
void _TAG_CLEANUP_SCOPE_STREAMING(Hash scope);
```

## Parameters
* **scope**:

## Research
```json
{
 "rva": "0x04466160",
 "calls": 1022,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "145993960 -> 141c98ca0: scope job with flags {..,2}, mode 2 only: workers on lists +0x160/+0x190 reset tag state and queue streaming jobs; filterless twin of _TAG_CLEANUP_SCOPE_STREAMING_WITH_FILTER. 1022 sites after _TAG_ACTIVATE_SCOPE.",
 "estimate": "SCRIPT::_TAG_CLEANUP_SCOPE_STREAMING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 145993960 -> 141c98ca0: flags {0,0,0,0,0,0,2}, mode 2 only: workers 142a0bd40/1429f90f0 on lists +0x160/+0x190 set tag state 2 (or 0 on failure) and queue job type 1; called after 0x83B0 on the same scope; STREAMING is still a guess"
}
```

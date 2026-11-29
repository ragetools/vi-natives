---
ns: HUD
confidence: rage.tools estimate low
---
## _SHOW_WARNING_MESSAGE_WITH_OPTIONS

```c
// 0x8D57FCA15522B1C4
Any _SHOW_WARNING_MESSAGE_WITH_OPTIONS(int p0, int p1, Any* p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044CE2F0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "HUD::_SHOW_WARNING_MESSAGE_WITH_OPTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash a, hash b, options*, style hash) -> int64 key: FUN_1444cee80 packs up to five (hash,bool) items into a struct with a mask, maps the style hash (0x5F9E8F30, 0x750CBA04, 0x6F1DB6BC, ...; default 0x9E2894F1) and calls FUN_142359940 on manager FUN_14131c0b0, returning (b<<32)|a; native.cs wraps it with a one-shot delegate (registered once through 0x2FF1727E1E30FCCF) that receives"
}
```

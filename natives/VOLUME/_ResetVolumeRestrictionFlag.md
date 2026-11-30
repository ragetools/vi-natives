---
ns: VOLUME
aliases: ["_RESET_VOLUME_FLAG"]
confidence: rage.tools exe-ghidra-medium
---
## _RESET_VOLUME_RESTRICTION_FLAG

```c
// 0xE1B0BCC79A07F917
int _RESET_VOLUME_RESTRICTION_FLAG(int volume, int flag, Any unused, BOOL p3);
```

## Parameters
* **volume**:
* **flag**:
* **unused**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x0446A030",
 "calls": 236,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "area via 144f1f810, flag <= 24 as 1<<flag, request built with the restriction builder shared with _SET/_RESET_VOLUME_RESTRICTION_TYPE and queued on DAT_14ab5ce68 with remove byte, returns request id; twin of 0x6879 (set); cell 2 unread",
 "estimate": "VOLUME::_RESET_VOLUME_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_14446ba00: handle via the script-area resolver FUN_144f1f810, request with 1<<flag (flag <= 24) and a remove byte queued on DAT_14ab5ce68 (FUN_141a0ea10), returns the request id; sits in a STREAMING run (REQUEST_NAMED_PTFX_ASSET < 0x102C < E1B0 < 0x1C5F < 0xD987 < 0x2E10 < SET_FOCUS_ENTITY); counterpart of 6879; noun VOLUME vs SCRIPT_AREA open"
}
```

---
ns: VOLUME
aliases: ["_SET_VOLUME_FLAG"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_VOLUME_RESTRICTION_FLAG

```c
// 0x6879640220779097
int _SET_VOLUME_RESTRICTION_FLAG(int volume, int flag, Any unused, BOOL p3);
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
 "rva": "0x0446A4C0",
 "calls": 234,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "area via 144f1f810, flag <= 24 as 1<<flag, request built by the restriction builder shared with _SET_VOLUME_RESTRICTION_TYPE, queued on DAT_14ab5ce68 with owning thread id, returns request id; set twin of 0xE1B0; scripts pass TAG_GET_AREA, 6",
 "estimate": "VOLUME::_SET_VOLUME_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_14446b150(area, flag <= 24, bool): area via FUN_144f1f810, request 1<<flag queued on DAT_14ab5ce68 with the owning script thread id, returns the request id; same builder as E1B0 without the remove byte; after SET_FOCUS_POS_AND_VEL; noun VOLUME vs SCRIPT_AREA still open"
}
```

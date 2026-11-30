---
ns: PED
aliases: ["_GET_PED_GRAPPLE_STYLE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_PED_GRAPPLE_ACTION

```c
// 0xF0290C1C8AC4EA52
Hash _GET_PED_GRAPPLE_ACTION(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCC700",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "When the ped (or the ped at +0x650) is grappling, returns the hash at +0x10888 of the brawling component (shared with GET_PED_GRAPPLE_STATE/_GET_PED_GRAPPLER); scripts compare to hashes. Must sort before GET_PED_GRAPPLE_STATE, so not GRAPPLE_STYLE.",
 "estimate": "PED::_GET_PED_GRAPPLE_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> hash at +0x10888 of component 0x2002a of the ped or of the ped resolved through +0x650; scripts compare it with GET_PED_GRAPPLE_STATE and hashes 0x36F06EFA/0xB30D6732/0x786B2FD7; decompiled scripts show it as _GET_PED_GRAPPLE_STYLE, which sorts after GRAPPLE_STATE and cannot be it"
}
```

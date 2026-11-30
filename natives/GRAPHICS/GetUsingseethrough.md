---
ns: GRAPHICS
aliases: ["_GET_WAVES_ENABLED"]
confidence: rage.tools exe-ghidra-official
---
## GET_USINGSEETHROUGH

```c
// 0x0B15CA92A2856813
BOOL GET_USINGSEETHROUGH();
```

## Return value

## Research
```json
{
 "rva": "0x03C0CBE0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> BOOL: same postfx list check as GET_USINGNIGHTVISION with hash 0x26B87DAC, the adjacent handler. Caller then calls 0xC9A1158E(0), a setter sorted just before SET_TIMECYCLE_MODIFIER (fits SET_SEETHROUGH). Official name; modpapi agrees.",
 "estimate": "MISC::_GET_WAVES_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: 140313300(0x26B87DAC), the same list check as 0x52AB; its setter 0xC9A1158E (just before SET_TIMECYCLE_MODIFIER) pushes 0x26B87DAC with priority 0x14 and strength 1.0 (140b2cb00) or pops it (142910600); estimate kept, hash unresolved",
 "scripthook_vi_guess": "GET_USINGSEETHROUGH",
 "scripthook_vi_confidence": "inferred-medium"
}
```

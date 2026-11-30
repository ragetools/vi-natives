---
ns: LAW
aliases: ["SET_STUNT_JUMPS_CAN_TRIGGER"]
confidence: rage.tools estimate low
---
## _SET_DISPATCH_PAUSED

```c
// 0x58B086DFD377A745
void _SET_DISPATCH_PAUSED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E82920",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_SET_DISPATCH_PAUSED",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool): 0x143eb94a0 stores it at +0x760 of the dispatch manager 0x1498f84c0; scripts set 1 then 0 around a scripted sequence (clubheli) or 1 at cleanup; sorts before SET_THIS_SCRIPT_CAN_BE_PAUSED",
 "scripthook_vi_guess": "SET_STUNT_JUMPS_CAN_TRIGGER",
 "scripthook_vi_confidence": "inferred-medium"
}
```

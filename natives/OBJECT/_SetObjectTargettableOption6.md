---
ns: OBJECT
aliases: ["SET_OBJECT_SPEED_BOOST_AMOUNT"]
confidence: rage.tools estimate low
---
## _SET_OBJECT_TARGETTABLE_OPTION_6

```c
// 0x59989637210610E8
void _SET_OBJECT_TARGETTABLE_OPTION_6(Object p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C175D0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_TARGETTABLE_OPTION_6",
 "estimate_confidence": "low",
 "estimate_evidence": "Targeting component 0x3B (shared with _SET_ENTITY_TARGETTABLE, created on demand) flag word +0x10 bit 0x800 set/cleared; scripts clear it beside SET_OBJECT_TARGETTABLE(0) and _SET_ENTITY_TARGETTABLE; which targeting option is unknown",
 "scripthook_vi_guess": "SET_OBJECT_SPEED_BOOST_AMOUNT",
 "scripthook_vi_confidence": "inferred-medium"
}
```

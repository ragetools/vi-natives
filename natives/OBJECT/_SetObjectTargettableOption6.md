---
ns: OBJECT
aliases: ["SET_OBJECT_SPEED_BOOST_AMOUNT"]
confidence: rage.tools estimate low
---
## _SET_OBJECT_TARGETTABLE_OPTION_6

```c
// 0x59989637210610E8
void _SET_OBJECT_TARGETTABLE_OPTION_6(Entity p0, BOOL p1);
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
 "estimate_evidence": "confidence:low: (object, bool) -> 144118960 -> 1412b3c60(entity, bool, 0xB): targeting component 0x3B (1412b3d10, created on demand via 14052a0c0) flag bitset +0x10 bit 0xB; _SET_ENTITY_TARGETTABLE (0x618B) maps its mask bit 6 (64) to the same flag 0xB, SET_OBJECT_TARGETTABLE uses flag 5, _SET_OBJECT_TARGETTABLE_FOCUS flags 9 and 7; scripts set 0 beside SET_OBJECT_TARGETTABLE(0), SET_ENTITY_CAN_BE",
 "scripthook_vi_guess": "SET_OBJECT_SPEED_BOOST_AMOUNT",
 "scripthook_vi_confidence": "inferred-medium"
}
```

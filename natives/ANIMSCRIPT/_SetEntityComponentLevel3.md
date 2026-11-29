---
ns: ANIMSCRIPT
confidence: rage.tools estimate low
---
## _SET_ENTITY_COMPONENT_LEVEL_3

```c
// 0xC20A8681434F3F40
void _SET_ENTITY_COMPONENT_LEVEL_3(Any p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03182960",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ANIMSCRIPT::_SET_ENTITY_COMPONENT_LEVEL_3",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity obj, float, float): raw stub (no Ghidra function) jumps to 143182ca0: component 0x11 (1459d7230) -> 14374b2b0 writes the pair at +0xac+4/+8; siblings 1E25 +0x88, 5320 +0x94, 0FB5 +0xa0: four 12-byte slots, this the fourth; animscript feeds four blackboard floats; what the levels are is not read"
}
```

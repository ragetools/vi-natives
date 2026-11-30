---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _TELEMETRY_EVENT_SET_ENTITY

```c
// 0x75302E20B47E958F
void _TELEMETRY_EVENT_SET_ENTITY(int eventId, int fieldIndex, Entity p2);
```

## Parameters
* **eventId**:
* **fieldIndex**:
* **p2**:

## Research
```json
{
 "rva": "0x044CAC40",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "1418437b0: instance 143dda010, field descriptor stride 0x50, type byte +0x4a must be 9 (else assert), writes via 143dda430; scripts set field 0 to an entity right after 0x4B19; siblings set int64 (0xBA77) and other types",
 "estimate": "MISC::_TELEMETRY_EVENT_SET_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, fieldIndex, entity) -> 1418437b0: instance 143dda010, field descriptor stride 0x50 type byte +0x4a must be 9 (else assert 0x5e02aa2f), writes via 143dda430; scripts set field 0 to an entity after 0x4B19"
}
```

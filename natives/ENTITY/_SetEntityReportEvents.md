---
ns: ENTITY
aliases: ["_SET_ENTITY_RENDER_SETTINGS"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_REPORT_EVENTS

```c
// 0x1490BD4CB4A1F498
void _SET_ENTITY_REPORT_EVENTS(Entity p0, Any p1, Any p2, Any p3, Any p4, int p5, BOOL p6, BOOL p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x03C14BC0",
 "calls": 1,
 "arg_cells": 9,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_REPORT_EVENTS",
 "estimate_confidence": "low",
 "estimate_evidence": "Builds count 0x38-byte records from script arrays (hash, 28/29, -1, -1) plus two BOOLs and submits them for the entity as message 0x2b. One shared.cs caller with one hash. Noun unknown."
}
```

---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _QUERY_SCREEN_MAP_ENTITY

```c
// 0xE0FCB7D6D18D9593
int _QUERY_SCREEN_MAP_ENTITY(int p0, int p1, int p2, float p3, float p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03C10090",
 "calls": 4,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "GRAPHICS::_QUERY_SCREEN_MAP_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot, int, int, float, float, BOOL) -> handle or -1: 143a1ad40 resets the 0x1c-byte slot record DAT_149165920[slot] and fills it from the slot table DAT_14ab42e40 (the bink slot table +0x60) and the arguments (143a15db0 -> 143a15f00), then 141fbc0f0 + map-entity manager 140a54d90 + 140d3b910 turn the result into a handle; callers pass max distance 1000.0 or FLT_MAX and poll the id"
}
```

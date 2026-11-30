---
ns: POPULATION
aliases: ["_ADD_AMBIENT_AVOIDANCE_RESTRICTION"]
confidence: rage.tools exe-ghidra-medium
---
## _ADD_AMBIENT_VOLUME_AVOIDANCE_RESTRICTION

```c
// 0x6B1BD1794A92BE59
void _ADD_AMBIENT_VOLUME_AVOIDANCE_RESTRICTION(Volume p0, Hash p1, int p2, Hash p3, Hash p4, Hash p5, int p6, BOOL p7);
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
 "rva": "0x044FBCE0",
 "calls": 136,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "shares 7 engine paths only with ADD_AMBIENT_SPAWN_RESTRICTION; creates a restriction over a volume with population mask 0x1FFFFE00, type 4; scripts call it beside _CLEAR_VOLUME_AREA; old AVOIDANCE name sorts before SPAWN, but it sits after"
}
```

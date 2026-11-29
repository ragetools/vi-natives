---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _SET_OBJECT_SCALE

```c
// 0xCC3E4B57B7CE42AB
void _SET_OBJECT_SCALE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17500",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(object, float) -> 143af97e0 on object component 0xA: early-out if +0x258 == value; rebuilds the physics archetype bound (phInst+0x170: 140f470f0, 142698400), stores +0x258 = value, copies the entity matrix and writes value + (-1.0, const 0x145fc6f48) into two w lanes (+0x1c, +0x2c), reinserts it (145270110, job 0x11 via 1402e5b80): a uniform scale; scripts pass 0.5, 1.0 (reset), 3 and a random 0."
}
```

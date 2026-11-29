---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _IS_LOCKED_DOOR

```c
// 0x3ADEA79DDF95AD81
BOOL _IS_LOCKED_DOOR(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD44A0",
 "calls": 257,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "door lookup then (flags+0x34 & 1) && (flags & 0x280000) != 0x80000; script lock helper: if lock && this(door) return, else 395(door,1,{mask|=1,value|=1}); unlock path sends mask 1 value 0 only when this() != 0, so it reads the locked bit; bracket IS_INTERPOLATING..IS_PED_D forbids IS_DOOR_LOCKED, word order forced"
}
```

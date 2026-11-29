---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPT_SIGNAL_DATA

```c
// 0x14854FAF0156CE5F
Entity _GET_SCRIPT_SIGNAL_DATA(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x029CC4A0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(signal hash, int) -> {int, object}: 1429cd450 = 1429cd460 with R9D=0 (peek, no dequeue) on the signal map; scripts call it after _IS_SCRIPT_SIGNAL_SET(0x8D14394A/0xF9D4E007,0) and read [1]->f_8 (payload set by _SET_SCRIPT_SIGNAL with a thread id)"
}
```

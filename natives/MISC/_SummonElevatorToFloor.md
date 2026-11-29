---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SUMMON_ELEVATOR_TO_FLOOR

```c
// 0x44237F5568BF8AB6
void _SUMMON_ELEVATOR_TO_FLOOR(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C1A8C0",
 "calls": 228,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "the first pass's \"script group\" is the elevator: 141979c80 is the elevator instance lookup (the same one 0x3E68/0x3138 read +0xb8 through) and scripts pass the elevator id fields that also feed 0x3E68; 142c12550 clears the command queue (142bf1180) then queues one entry {floor p1, type 3, bool p2} (142bed820), which 142bede50 turns into destination floor +0xa0 and up/down; p2 lands in +0x9d and su"
}
```

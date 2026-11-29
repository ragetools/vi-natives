---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_ELEVATOR_QUEUE

```c
// 0x21E712425D4C26DC
void _CLEAR_ELEVATOR_QUEUE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C18A70",
 "calls": 183,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "142bf1180 zeroes +0x38, which is the count of the elevator instance's command queue (+0x30, 0x20-byte entries {floor, time, ..., type}) that 142bed820 appends to and 142bedb80/142bede50 consume to set the destination floor +0xa0 and direction; then 142bedc70 re-evaluates from the floor position +0xb8; 0x44237F5568BF8AB6 clears the same queue before queueing one floor"
}
```
